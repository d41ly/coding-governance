"""check_policy.py - the policy kit's arms, run over a repository, and the fixture that proves each
one can red (TOOL-dGroundRules-1).

    python <this kit>/check_policy.py [--repo <dir>]   # every arm in ARMS; exit 0 green, 1 red
    python <this kit>/check_policy.py --fixture [--strict-from <dir>] [<case>]  # every case, or the one named
    python <this kit>/check_policy.py --live   # headless sessions under a rendered agent limit

`<dir>` defaults to the git top level of the working directory. Each arm prints
`policy-check: <arm> · <n> finding(s) · <population>`, then one line per finding. What a population
of zero means each `ARMS` entry declares as its `empty` (TOOL-dGroundRules-21 S5): `finding`, so an
arm that read nothing cannot read green, or `announce`, where an empty population is a legal state,
which prints `policy-check: <arm> · not graded · <why>` and no finding. An arm may also announce
itself, answering None for its population, where its subject cannot exist yet.

THE ARMS read the repository's `.governance/policy.toml` and this kit's catalogue and shrink-only
list: `arm_schema` grades each file key with the value check, `arm_shape` audits the catalogue's
rows, `arm_summaries` grades the list as `policy.py lists --check` does, `arm_direction` reds a
loop bound or deadline row that does not declare `direction = "raise-loosens"` (TOOL-dGroundRules-11),
and `arm_on_invalid` reds what `policy.py check` refuses at HEAD (TOOL-dGroundRules-4).
`arm_adapter_defaults` reds a row of a kit's own `POLICY_DEFAULTS` that is not its catalogue row's default
(DEPL-dShippedRelease-125).
`arm_reader_coverage` reds a catalogue key whose owner build has landed by `derive_landed_builds`
(every spec's status header terminal, read at the landed revision, or a build-kind run record with a
first-parent landing merge, TOOL-dLandedOwners-1), and that no call of READER_SHAPES in the tracked code reads,
by a literal or by a name bound in the same file: a module constant (TOOL-dGroundRules-8, TOOL-dLandedOwners-2),
a Python LOCAL_BINDING or a Python FOR_BINDING over a tuple of literals (TOOL-aDeferredReader-3), or by a Python
call's `%s` template, each hole read as the literals its own file passes there (DEPL-dShippedRelease-170); it
grades nothing until an owner lands, and announces so. A key whose consumer sits outside the scanned
code is declared in this kit's authored `unscanned-readers.txt`, one row `<key> <path> <reason>`
(TOOL-dLandedOwners-3): a graded, unread, declared key whose path is a tracked file the scan does not
open prints `reader coverage: <key> (owner <o>) declared outside the scan at <path>: <reason>` and
is never counted as read. A graded, unread, undeclared key that tracked specs of its owner's spec
folder carry as `**Carries:** node:policy-key.<key>`, every one reading DEFERRED in the working tree,
prints `reader coverage: <key> (owner <o>) has no reader, and every spec carrying it is DEFERRED:
<paths>` instead of a finding (TOOL-aDeferredReader-1). A key the branch adds over its compare base is
graded too before its owner lands, `read_added_keys`, and one that a live unit declaring other files
carries is announced and not red (TOOL-aPunctualDriver-4). Findings keep the list true: a line that is not a row, a key no
catalogue row names, a key on a second row, and, for a graded key, a row the scan now reads, a path
not tracked, or a path the scan reads. The list is withheld from installs, where it is absent and
reads as no rows. The mirror's
three (TOOL-dGroundRules-5): `arm_mirror_parity` reds a working-tree `.governance/policy.json` that
differs from its render at HEAD, or is absent where HEAD carries the policy file or a mirror, and
announces otherwise (TOOL-dGroundRules-21 S15); `arm_mirror_landed` reds a key the policy file at
the landed revision sets that the helper `policy-mirror.js` and the reader answer differently, one
`node` call per key; `arm_mirror_readers` reds a tracked code file outside this kit, the memory root,
`help/` and the self-tests that READS `policy.json`, by `arm_single_reader`. `arm_legacy_homes` reds
each report `policy.py lists --check` makes on the legacy-homes list (TOOL-dGroundRules-7), a ledger
population gov's govkit registry registers at `memory/project/legacy-homes.txt` (TOOL-dWitnessedBar-20);
in any tree but gov's source tree, as in every install, it prints `policy-check: arm_legacy_homes ·
not graded · <why>` (TOOL-dGroundRules-17). `arm_reader_join` grades the shrink-only `unnamed-keys`
population, the catalogue keys no clause on their owner build's row of the design view names, as
`policy.py lists --check` does (KICK-dKeptSession-19), a gov-own ledger population at
`memory/project/unnamed-keys.txt` (KICK-dKeptSession-69); where every `DESIGN_*` key is blank, as in
every adopter, or the tree is not gov's source tree, it prints `policy-check: arm_reader_join · not
graded · <why>`. `arm_purposes` grades the catalogue's `[[namespace]]` rows and the shrink-only
`unpurposed-namespaces` population, the policy namespaces no row purposes, a gov-own ledger
population at `memory/project/unpurposed-namespaces.txt` (KICK-dKeptSession-69), as
`memory.map-purpose`'s default `review` says (KICK-dKeptSession-16): a new namespace that declares
no purpose reds, a listed one prints `policy purposes: <a> awaiting review · <names>`, and any other
value of the key prints that it is dTotalRecall's to arm and is graded as `review`; in any tree but
gov's source tree the population is not graded and every unpurposed namespace prints as awaiting
review.

THE FIXTURE makes one git repository per case under the system temp directory, with a short prefix
because a long path fails a Windows clone: a copy of this kit's catalogue and list at the kit's own
path in its repository, and a policy file at its scaffold, committed, with a remote-tracking ref at
that commit. Each case plants its break on the copy and runs its arm, which must red NAMING the
planted key, then runs the arm again on the unplanted copy, which must be green. Each plant edits a
real shipped row where one serves. WHAT IT DOES NOT CHECK: that the shipped catalogue's values are
v2's, which is the build's acceptance probe, not an arm.

`adopter-fresh-target` is an outcome case, no plant (TOOL-dGroundRules-16): this kit installed into a
fresh `git init` by the deployer, its `apply` with the closure of its `requires`, run from a
scratch clone whose HEAD commits the working tree under test, so an uncommitted edit is graded
(TOOL-dGroundRules-26), and only through `run_govkit`, which refuses the source's own root, the
refusal `govkit-source-root-refused` observes (TOOL-dGroundRules-27), the tool root compared with the receipt both ways (TOOL-dGroundRules-24),
`--scaffold`, then `--check` with the install staged and again once it is committed, where every arm
must grade clean or announce; and the README's "Each arm in an adopter" table joined to ARMS both
ways. Green on a correct build; its RED is a failed snapshot step, a refused `apply`, a stray or
missing receipt path, or an arm that finds a problem in an adopter's tree.

`reader-landed` and `reader-parsed` are outcome cases too (TOOL-dGroundRules-2): each builds its own
repositories, runs `policy.py get` in them and prints one line per observation. `reader-landed`
reds a read of the working tree or of local HEAD without `--rev`, a fallback past a refused revision,
key or remote ladder; `reader-parsed` reds a policy file line that runs, or one that is not TOML
read as a value.

`resolution-order` is an outcome case (TOOL-dGroundRules-3), one repository per scenario read at
`--rev HEAD`: it reds a default read over a key the file sets, an unset key or an absent file that
refuses or reads anything but the catalogue default with its case's reason, and a row with no
default that prints a value; that row is planted in a copy of this kit, never in the tracked
catalogue. Its preset scenarios (KICK-dKeptSession-2) red a file naming `strict` whose
`hooks.bypass` reads anything but `refused` from `preset` in `get` and in the mirror, a preset
winning over the file's own `hooks.bypass`, a declared `[presets.ours]` whose own key or `strict`
base is not read, and a kit copy carrying `presets.py` and no store that reads a value or escapes
its refusal. `preset-every-key` reads every key each shipped preset assigns, which must answer its
preset value from `preset`, every `never` key but `preset`, which must answer as the absent
file's does, and every derived row the preset leaves unassigned, which must raise the absent file's
`DerivedDefault` refusal (KICK-dKeptSession-34), in process, one line per preset; any other key the
preset leaves unassigned reds naming it. `preset-derived-cap` runs `budgets.py resolve --explain`
for one derived switch cap over an empty file and under `strict`, and reds a value or source the
two rows do not share, or a mode that is not `warn` and strict's `refuse`.

`on-invalid-classes` and `on-invalid-strict` are outcome cases (TOOL-dGroundRules-4). The first plants
each failure class of the invalid-file branch in its own repository, and reds a default or the invalid
file's own value read while the file is invalid, a fallback past `refuse`, and an `arm_on_invalid`
silent over a malformed file with no valid revision. The second reads v2's `[presets]` table from the
one file directly in the directory `--strict-from` names whose name ends `-architecture-v2.md`, red
naming the count when there is none or more than one, derives its population, plants strict's value of
each kept key in a valid revision with a malformed one after it, and reds any read that is not
strict's value from `last-valid` or an empty population; with no `--strict-from` it prints NOT RUN,
which is never a pass.

The fixture's repository also carries a tracked consumer outside the kit, `consumer/consumer.js`, that
reads policy through the helper, and the mirror rendered at its commit in the working tree.
`mirror-hand-edited`, `mirror-absent` and `mirror-direct-reader` are plant cases of the mirror's
parity and readers arms. `mirror-worktree-loosened`, `mirror-stale-last-valid`, `mirror-stale-refuse`
and `mirror-absent-refuse` are outcome cases (TOOL-dGroundRules-5): each copies policy.py,
policy-mirror.js and policy-shim.sh into the kit copy, pushes a landed revision L to a bare remote,
and asserts what the helper, the roles kit's spawn-guard.js and `arm_mirror_landed` answer there.
`mirror-landed-parity` holds the shim's `landed` to `derive_landed_revision` in six ladder states.
`mirror-input-parity` (KICK-dKeptSession-59, KICK-dKeptSession-62) holds policy-mirror.js's `MIRROR_KIT_INPUTS`, each
name spelled by `derive_kit_rel`, joined with its `MIRROR_LEGACY_INPUTS`, to `derive_mirror_inputs`
in one join, each list read by its one `const`, `let` or `var` declaration, and stages three plants
of its own: a header comment spelling a list, a doubled declaration and an absent one
(KICK-dKeptSession-63).
`mirror-commit-rewrite` (TOOL-dGroundRules-65) commits the mirror rendered at its parent, rewrites
that commit with `git commit-tree` as the lander does, and reds a `mirror --check` that is not fresh
at either commit, or a helper reading the rewrite that leaves the render's `{rev}` unfilled.
`mirror-landed-merge` (TOOL-dGroundRules-14) replays the lander's landing: a branch's policy change
merged `--no-ff` onto main, the mirror rendered over the merge, the merge rewritten by `commit-tree`
over its parents and pushed as main; it reds a mirror the check, `arm_mirror_parity` or the helper
calls stale at that rewrite.

The `guard-*` cases are outcome cases of the minimal guard (TOOL-dGroundRules-6): each copies
`guard.py`, `guarded-paths.txt` and `policy.py` into the kit copy, commits a policy file capping a
tracked `.claude/skills/x/SKILL.md`, whose key carries slashes and a leading dot, and `small.md`, and
the spec folder's class row (TOOL-dGroundRules-21 S22),
beside a runtime table setting agents-in-flight to 4, stages its plant from `GUARD_PLANTS`, and
judges `guard.py --staged` by its exit code and the reasons it prints. `guard-admits-raise` is the one
plant that must exit 0; `guard-merge-side` concludes a conflicted merge with the branch's side, exit
0, then with a third text, exit 1. The mirror shape's three (TOOL-dGroundRules-19): `guard-mirror-render`
commits a catalogue row and stages the regenerated mirror alone, exit 0; `guard-mirror-beside-catalogue`
stages it beside the row, exit 1; `guard-mirror-branch-green` commits the admitted mirror on a branch
and reads `mirror --check` fresh at the new HEAD. The live run's three (PLAY-dOrderedCharter-84) stage
the deploy and instructions edits on a branch `run/t` whose committed run-state record and driver
decide: `guard-run-live` exits 0 in either `run-branch` spelling, `guard-run-terminal` exits 1 on
`LANDED`, `ABORTED` and a removed driver, and `guard-run-other-branch` exits 1 on a branch no record
at HEAD names, a record only staged, and a detached HEAD; none stages the policy file. The policy file's
own four on that branch (TOOL-dBoundRoles-95), a tracking ref naming the landed file: `guard-run-policy`
exits 1 on the file alone under either `run-branch` spelling, beside `.governance/deploy.toml`, deleted,
retyped, renamed away and added, with `policy-file.guard` switched in the commit or in an earlier one of
the run, with the catalogue's default moved by the run over a valid and an invalid landed file, with the cap
census and then a catalogue row moved by the run so that a landed `owner-only` reads invalid over an older
opened revision (TOOL-dBoundRoles-96), and with no landed revision; `guard-run-policy-open` exits 0 under each value that opens the file and, under
`owner-only`, on the argued raise; `guard-run-policy-merge` exits 0 on a merge taking the branch's side and 1
on a third text; `guard-run-policy-reader` (TOOL-dBoundRoles-96) exits 1 on each output of a stub reader that
is no answer, and reads no value from a reader that does not start. The rendered-paths shape's six
(TOOL-dBoundRoles-6 S2) commit a `.claude/roles.json` the list names and stage one change of it, the
renderer a stub beside the kit copy exiting as its `rc` file says: `guard-render-admitted` exits 0 on a
stub exiting 0; `guard-render-drift` exits 1 naming the stub's drift line; `guard-render-unstaged` exits
1 on a working tree moved after staging; `guard-render-deleted` on the index removed;
`guard-render-no-kit` on no renderer to find; and `guard-render-beside` on the index staged beside
`.governance/deploy.toml`, which leaves the shape.

`legacy-homes` is an outcome case (TOOL-dGroundRules-7): per case, a repository holding a copy of
policy.py, gov's govkit registry, the memory-tree kit's ledger factory, a `.unattended.conf`, a gate
file and a house file where the copy resolves HOUSE_HOME, pushed to one bare remote with the legacy
list seeded by the factory's `seed` (TOOL-dWitnessedBar-20 S8), so the landed revision resolves. Each
case plants its break and judges the copy's `lists --check` and `lists --write` by exit code and
exact reports, printing `case <name>: red|green`; `drain-merge` merges two drains through the row driver.

`reader-coverage` is an outcome case (TOOL-dGroundRules-8): per case of RC_CASES, a repository holding
a kit copy whose catalogue carries the planted key, a planted spec under `bPlanted`'s build folder and
the planted consumers, pushed to one bare remote, then the spec's working-tree token; it judges
`check_reader_coverage` by the key it reds and the count it grades, printing `case <name>: red|green`.
`reader-coverage-declared` (TOOL-dLandedOwners-3) builds that repository per case of RD_CASES with the
case's list written to `unscanned-readers.txt` in the kit copy, and judges its findings' texts, its
graded count and the disposition or announce line its stdout must hold.
`reader-coverage-deferred` (TOOL-aDeferredReader-1) builds `reader-coverage-carried`'s
`carried-landed` repository per sub-case of RC_DEFERRED, its listed units carrying RC_CARRIES and
unit 2's working-tree token rewritten where the sub-case names one, and its plant, where it names
one, written in the working tree after the push and `git add`-ed where staged (TOOL-aDeferredReader-2
S3). It judges whether the planted key is disposed, every carrier DEFERRED, or stays the one finding,
a disposed sub-case by one stdout line equal to the disposition naming its carriers in the order the
fixture spells. `reader-coverage-added` (TOOL-aPunctualDriver-4) pushes a catalogue to the remote's
main and adds the planted key on a branch, per sub-case of RC_ADDED, and judges the count added, the
finding, the announcement and the disposition, or, per sub-case of RC_UNCOMPARED, the printed reason no
key was compared. Each sub-case of the seven runners that build a kit copy runs inside
`read_import_state`'s hold, so `sys.modules` and `sys.path` are put back after it, and `run_fixture`'s
module-state arm reds a case that leaves a memory-tree module bound outside the real kit.

The `limit-` cases are outcome cases of the agent limit (TOOL-dGroundRules-10), one repository each
with no remote, so local main is its landed revision. `limit-conf-lowers`, `limit-conf-no-raise` and
`limit-conf-malformed` plant `.agent-cap.conf` and read `policy.py get runtime.agents-in-flight`, the
last `policy.py mirror --print` too, which must refuse at the same line;
`limit-conf-mirror` and `limit-conf-last-valid` (TOOL-dGroundRules-15) plant a lowering, the second
over a malformed file whose last valid revision sets 6, render the mirror and red a `get` or a
helper reading the fresh mirror that does not answer the lowered value;
`limit-settings-render` commits two policy values and runs `policy.py settings`;
`limit-settings-trailer` (TOOL-aLighterUnit-4) changes and removes the charter's commit trailer and reds a
render or a check of `attribution.commit` that misses it, or that loses a planted key, and
`settings-after-charter` reds a settings row that does not name a later stage than the charter's; the seven `limit-hook-`
cases copy the roles kit's spawn-guard.js and the hooks kit's scratch-guard.js beside a copy of this kit, so rule 7 reads
the fixture's own limit, and judge each call by its exit code and the text its criterion names;
`limit-hook-writer-split` (TOOL-dGroundRules-18) runs the workflows kit's build-harness template,
rendered at 6, through that kit's `check-verifier-fanout.js`, given the scratch-guard.js copy, which holds rule 2
since TOOL-dFairHearing-16, so rule 2 judges its `gov:fixed-writers` split by that limit, and runs
that kit's `check-review-join.js`, which holds rule 5, over a case holding a ref-keyed verdict join.

THE SIZE CAPS (TOOL-dGroundRules-9) add two arms and three kinds of case. `arm_limits_readers` reds a
tracked code file outside this kit, the memory root, `help/` and the self-tests that reads the
template-size limits file on a line that is not a comment or a docstring, or names `LIMITS_NAME`,
the second row of `arm_single_reader` (TOOL-dGroundRules-21 S20, S29); `arm_kit_copies` reds a
statement of that code or of a self-test naming the reader and some, not all, of the modules it
imports (TOOL-dFullSatchel-2); `arm_cap_census` joins
`caps.toml` to the tree both ways, announcing a row whose enforcer does not ship or whose kit is not
installed (TOOL-dGroundRules-17). `budgets-pinned-outside`, `budgets-pinned-exempt`,
`budgets-pinned-unknown` and `budgets-family-value` are plant cases of `arm_schema`. The other named
`budgets-` cases are outcome cases, one repository per observation. One `budgets-cap-<name>` case per
census row, declared in CAP_CASES, builds a scratch repository on main with no remote, plants the
cap's subject over its value, read from the source, and runs the row's enforcer under `warn` and under
`refuse`: a `switch` row must warn and pass, then refuse naming `budgets.enforce`, and one that is not a
family runs a third time with its value at 0 in the policy file, which must pass unchecked
(TOOL-dGroundRules-75); an outside row must
answer the same under both, and the reader must refuse to answer it.

WHAT SHIPS (TOOL-dGroundRules-17) adds two cases that read only this kit and its source repository,
so they hold on gov's tree alone. `legacy-homes-present` reds a govkit registry that does not register
`legacy-homes` once with its home a file, or a `legacy-homes.txt` in this kit's directory
(TOOL-dWitnessedBar-20 S8), or a `kit.toml` whose `project-owned` rules do not name
`unscanned-readers.txt` (TOOL-dLandedOwners-4 S3). `budgets-ships-join` reds a
census row whose `ships = false` disagrees with the deployer registry's `[[exempt]]` paths either way,
naming the row, and a registry that exempts no census enforcer.

WHERE IT INSTALLS (TOOL-dGroundRules-22): `arm_cap_census` reads a tree with a
`.governance/install.json` as an adopter, grading each shipped row of an installed kit at its
`installed` path, except a source-mode receipt, gov's own (TOOL-dSafePassage-103), read as no receipt
is. With no receipt (TOOL-dGroundRules-29) a tree holding one `<tool-root>/govkit/registry.toml`
with the tool root 0 to 2 deep is the source, each row graded at its `enforcer`; a tree holding none is unadopted, every
row announced and none graded; two are a finding naming both. `census-receiptless-target` reads a
bare repository so, then again with the registry copied in, where every enforcer reds.
`census-ambiguous-registry` (TOOL-dGroundRules-34 S13) is a plant case of `arm_cap_census`: two
registries, one and two deep, red as the one finding naming both, and green unplanted.
`census-window-edge` (TOOL-dGroundRules-39) is an outcome case on the window's edges: a `<d>` three
deep and a bare top-level `registry.toml` are never candidates, and a two-deep one always is.
`census-adopter-receipt` is an outcome case: a planted receipt naming no `check-line-length`, each
named kit's enforcers at their `installed` paths, read green with the line-length row announced, red
naming `manifest-bytes` once its planted enforcer is deleted, and green again restored.
`budgets-ships-join` holds those two fields to the deployer on gov's tree (TOOL-dGroundRules-23): it
loads the deployer from the source repository and reds, naming the row, the entry and the destination,
a shipped row whose `kit` does not write its enforcer at `installed`, or whose enforcer another entry
writes.

THE MINORS BATCH (TOOL-dGroundRules-21) adds outcome cases, each named in its function's docstring:
`adopter-suite` runs the adopter's sibling suite; `on-invalid-utf16`, `on-invalid-shallow` and
`resolution-derived-default` the reader's refusals; `mirror-stale-legacy`, `mirror-shim-exit-one`
and `mirror-absent-adopter` the mirror's; `legacy-homes-main-dropped` the lists' one compare base;
`reader-coverage-relocated` and `reader-quoted-pattern` reader coverage; `limit-settings-elsewhere`,
`limit-hook-settings-malformed`, `limit-hook-reader-throws` and `limit-fresh-target-spawn` the agent
limit's settings; `budgets-zero-cap`, `budgets-reader-refused` and `limits-reader-docstring` the
size caps. `budgets-unset-derived` (TOOL-dGroundRules-62) reads an unset cap's derived default as no
file value under the last valid revision, and an unparsed file with none before it as a refusal.

Rule 7 bounds every settings layer it reads (TOOL-dGroundRules-61): `limit-settings-elsewhere-project-over`
refuses a project file above the limit beside a declared file at it, `limit-settings-declared-absent`
refuses a `GOV_SETTINGS_JSON` that names no file, and `limit-settings-elsewhere` plants the project
file at the limit before its declared file goes above it.

`limit-hook-landed-unread` (TOOL-dGroundRules-73) moves the limit fixture to `master`: with no remote,
then with one remote and no remote HEAD, rule 7 must deny naming the missing `main` ref and its remedy
and never `settings --write`, and admit under `GOV_DEFAULT_BRANCH=master`, then after
`git remote set-head <remote> -a`.

`--live` (S9) is no case: it drives headless `claude -p` sessions in a fixture repository under a
rendered limit and under a control with none, reads each agent's start and end stamps, and prints
each run's peak overlap. It costs real sessions, so no leg runs it.

`pass-and-lane-adopter` and `pass-and-lane-gov` (TOOL-aNimbleMend-12) are outcome cases, both run by
`run_pass_lane_case`: one pass-leg run and one inline red fix in the order a build runs them, in an
installed scratch adopter and in a clone of the tree under test, with `bar.inline-red-fixes` and
`pass.fast-legs` each on and off. Its docstring holds the steps and what neither case checks.

`arm_presets` (KICK-dKeptSession-1 S5) grades the shipped preset store beside the kit,
`presets.check_presets`' findings, then two halves comparing each preset's load, `presets.load_preset`
through the loop kit's `guard.py --expansion`, with that rule run on each `[[selects]]` pair the preset
assigns: the by-key half reds a refusal whose key and value no `[[selects]]` row names, the row-named half
a row-named pair the rule refuses and the load admits; a pair the rule admits is named `presets-core-only ·
not graded` until TOOL-dDeclaredLoop-101's judgement refuses it, and a loop kit that does not resolve
announces both halves. Its cases are outcome cases: `presets-complete` plants a cut key, a refused value,
the default preset off a default and a fifth table on a copy of the store; `presets-derived`
(KICK-dKeptSession-33) a key on a derived row the store leaves unassigned, a derived default's text as a
value, a stage key one preset lacks, a literal-default row in the `literal` list and the default preset's
`review.build` off the member its row's text names for that stage (KICK-dKeptSession-56); `presets-pairs` a broken pair in
a preset, which the arm and `presets.py check` both red, then `policy.py check` admitting a file whose one
revision sets a round count past its preset's ceiling, since the pair rules judge the store alone (§8
F10); `presets-repo` a repository preset admitted and refused; and `presets-core-only` copies this kit,
the loop kit whole and the playbook kit's `layers.toml`, its core rows stripped of the release slot,
loads `standard` and `strict` there and reds a load refusing by key or admitting every value. WHAT THEY
DO NOT CHECK: a core-only install's own refusal of `after-release-verifies`, which the register copy
stands in for until that ask lands; the four loads over the shipped register, which `policy check`
grades over the real tree; and a repository file's round count above its ceiling, which the loop kit's
`review_bounds.py` refuses and its own fixture plants.

Later units add arms to ARMS and cases to CASES.
"""
import ast
import contextlib
import fnmatch
import hashlib
import importlib.util
import io
import json
import os
import posixpath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import tokenize
import tomllib
import unittest.mock
from collections import namedtuple
from pathlib import Path

sys.dont_write_bytecode = True  # a gate leg leaves no bytecode cache in an adopter's kit dir
import policy  # noqa: E402  (the module beside this file)
import budgets  # noqa: E402  (the size caps' module beside this file, TOOL-dGroundRules-9)
import presets  # noqa: E402  (the named presets' module beside this file, KICK-dKeptSession-1)
import atexit
import pathlib


# >>> remove_tree_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A TREE REMOVAL THAT NEVER SWALLOWS A READ-ONLY FILE (TOOL-dQuietDisk-9 S1). git writes its objects
# read-only, and on Windows an unlink of one raises, so `rmtree(..., ignore_errors=True)` left every
# fixture repository's objects in the temp folder. The hook clears the bit on the failing path and
# retries it once; a removal that still fails raises nothing and answers False, as `ignore_errors` did.
def remove_tree(path) -> bool:
    """`path` removed, read-only files included; True when it is gone. Never raises."""
    def set_writable(func, failed, _exc):
        try:
            os.chmod(failed, 0o700)
            func(failed)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=set_writable)
    except OSError:
        pass
    return not os.path.lexists(path)


@contextlib.contextmanager
def build_scratch_dir(prefix=None):
    """A fresh `tempfile.mkdtemp` directory for the `with` block, removed by `remove_tree` on exit."""
    made = tempfile.mkdtemp(prefix=prefix)
    try:
        yield made
    finally:
        remove_tree(made)
# <<< remove_tree_py

# >>> owned_work_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# THE OWNED ROOT A PROCESS SITS IN: the nearest of `path` and its parents named `gate-work.*` and
# holding an `owner` file, a bar's `$WORK` or a suite's own root (TOOL-dQuietDisk-9 S2).
def resolve_owned_work(path):
    """The owned `gate-work.*` directory at or above `path`, a pathlib.Path, or None."""
    here = pathlib.Path(path).absolute()
    for d in (here, *here.parents):
        if d.name.startswith("gate-work.") and (d / "owner").is_file():
            return d
    return None
# <<< owned_work_py

# >>> owned_tempdir_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A PYTHON SUITE'S OWNED ROOT (TOOL-dQuietDisk-9 S2, S9). Nested in an owned root, a bar's or another
# suite's, it takes that temp dir and makes nothing. Otherwise it sweeps each dead `py:` owner's root
# of this repository, or of a common dir that names no directory, makes `gate-work.*` with an owner
# line and `tmp`, points `tempfile` and the `TMPDIR`, `TEMP` and `TMP` its children read there, and
# removes the whole root at exit. A kill leaves the root with its owner, for the next suite to sweep.
def read_pid_alive(pid) -> bool:
    """False only when `pid` is provably gone; any error reads as alive, so a sweep can only keep."""
    if os.name == "nt":
        # Never `os.kill` here: signal 0 on Windows is CTRL_C_EVENT, sent to the pid's console group.
        try:
            import ctypes
            k32 = ctypes.WinDLL("kernel32", use_last_error=True)
            k32.OpenProcess.restype = ctypes.c_void_p
            handle = k32.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
            if not handle:
                return ctypes.get_last_error() != 87  # ERROR_INVALID_PARAMETER: no such process
            try:
                code = ctypes.c_ulong()
                if not k32.GetExitCodeProcess(ctypes.c_void_p(handle), ctypes.byref(code)):
                    return True
                return code.value == 259  # STILL_ACTIVE
            finally:
                k32.CloseHandle(ctypes.c_void_p(handle))
        except (OSError, AttributeError, ValueError):
            return True
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except (OSError, ValueError):
        return True
    return True


def scan_dead_scratch(ambient, common) -> list:
    """Removes each `gate-work.*` directly under `ambient` whose owner names a dead `py:` pid and
    `common`, or an absolute common dir that names no directory; an empty `common` removes nothing.
    Returns the roots removed, and says one stderr line per root it sweeps."""
    removed = []
    if not common:
        return removed
    try:
        names = sorted(os.listdir(ambient))
    except OSError:
        return removed
    for name in names:
        root = os.path.join(ambient, name)
        if not name.startswith("gate-work.") or not os.path.isdir(root):
            continue
        try:
            with open(os.path.join(root, "owner"), encoding="utf-8") as fh:
                fields = fh.readline().rstrip("\r\n").split("\t")
        except (OSError, UnicodeDecodeError):
            continue
        pid = fields[0][3:] if fields[0].startswith("py:") else ""
        if len(fields) < 2 or not (pid.isascii() and pid.isdigit()):
            continue
        if fields[1] != common and (not os.path.isabs(fields[1]) or os.path.isdir(fields[1])):
            continue
        if read_pid_alive(int(pid)):
            continue
        print(f"owned-scratch: sweeping the scratch of a dead suite (pid {pid}): {root}", file=sys.stderr)
        if remove_tree(root):
            removed.append(root)
    return removed


def init_owned_tempdir() -> str:
    """The temp dir this process's scratch lands in, owned and removed at exit; see the block's head."""
    ambient = tempfile.gettempdir()
    if resolve_owned_work(ambient) is not None:
        tempfile.tempdir = ambient
        return ambient
    try:
        got = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                             capture_output=True, text=True, encoding="utf-8", errors="replace",
                             check=False, stdin=subprocess.DEVNULL)
        common = got.stdout.strip() if got.returncode == 0 else ""
    except OSError:
        common = ""
    scan_dead_scratch(ambient, common)
    root = tempfile.mkdtemp(prefix="gate-work.", dir=ambient)
    atexit.register(remove_tree, root)
    staged = os.path.join(root, f"owner.{os.getpid()}.tmp")
    with open(staged, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"py:{os.getpid()}\t{common}\t{int(time.time())}\n")
    os.replace(staged, os.path.join(root, "owner"))
    tmp = os.path.join(root, "tmp")
    os.mkdir(tmp)
    tempfile.tempdir = tmp
    for name in ("TMPDIR", "TEMP", "TMP"):
        os.environ[name] = tmp
    return tmp
# <<< owned_tempdir_py


KIT = policy.KIT
POLICY_FILE = (".governance", "policy.toml")
POLICY_REL = "/".join(POLICY_FILE)
FIXTURE_REMOTE = "upstream"
PLANTED = "zz.planted"


def load_rows(kit):
    """-> (rows, None), or (None, the one finding a catalogue that does not parse is)."""
    try:
        return policy.load_catalogue(kit), None
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return None, (policy.CATALOGUE, f"does not parse: {exc}")


def arm_schema(repo, kit):
    """Each problem `policy.validate` finds in the policy file: a key its catalogue row refuses, and a
    key no row matches (TOOL-dGroundRules-4 re-points this arm through the one judge), and the
    `[budgets]` table's rule over the cap census `repo` holds at this kit's path (TOOL-dGroundRules-9).
    A census that does not read, or a file that is not UTF-8, is the one finding. No policy file, or
    one setting no key, is a population of 0, which this arm announces (TOOL-dGroundRules-21 S5). The
    rows are the catalogue's joined with the working tree's overlay `[[policy]]` rows, so an `adopter.`
    key is judged against its row (PLAY-dOrderedCharter-32 S7)."""
    rows, bad = load_rows(kit)
    if bad:
        return 0, "the catalogue did not parse", [bad]
    overlay = Path(repo, policy.OVERLAY_REL)
    try:
        rows = rows + policy.parse_overlay_policies(overlay.read_text(encoding="utf-8") if overlay.is_file() else None)
    except (policy.Refusal, UnicodeDecodeError) as exc:
        return 0, f"{policy.OVERLAY_REL} did not read", [(policy.OVERLAY_REL, str(exc))]
    path = Path(repo, *POLICY_FILE)
    if not path.is_file():
        return 0, f"{POLICY_REL} is absent, so no key was graded", []
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        return 0, f"{POLICY_REL} did not decode", [(POLICY_REL, f"not UTF-8: {exc}")]
    try:
        census = budgets.read_cap_census(repo)
    except policy.Refusal as exc:
        return 0, "the cap census did not read", [(f"{exc.path}:{exc.line}", exc.why)]
    problems = policy.validate(text, rows, census)
    if problems and not problems[0].key:
        return 0, f"{POLICY_REL} did not parse", [(POLICY_REL, f"does not parse: {problems[0].why}")]
    n = sum(1 for _ in policy.scan_keys(tomllib.loads(policy.derive_bomless_text(text)), rows))
    return n, f"{n} key(s) of {POLICY_REL} against {len(rows)} row(s)", [(p.key, p.why) for p in problems]


def arm_shape(repo, kit):
    """Each finding of the catalogue's shape audit."""
    rows, bad = load_rows(kit)
    if bad:
        return 0, "the catalogue did not parse", [bad]
    sets = [r for r in rows if isinstance(r.get("allowed"), dict) and r["allowed"].get("type") in policy.SET_TYPES]
    never = sum(1 for r in sets if r.get("empty") == "never")
    return len(rows), f"{len(rows)} row(s), {len(sets)} set-valued, {never} never-empty", policy.check_shape(rows)


def arm_summaries(repo, kit):
    """Each finding of `policy.py lists --check`: the shrink-only list against the catalogue and its base."""
    rows, bad = load_rows(kit)
    if bad:
        return 0, "the catalogue did not parse", [bad]
    with policy.run_without_git_env():  # the base `lists --check` reads, by the one comparison
        compare = policy.resolve_compare_base(kit)
    findings, note = policy.check_list(kit, compare)
    return len(rows), f"{len(policy.derive_unsummarised(rows))} of {len(rows)} row(s) unsummarised · {note}", findings


def arm_direction(repo, kit):
    """Each `check_direction` pair; the population is the rows `derive_bounds` selects."""
    rows, bad = load_rows(kit)
    if bad:
        return 0, "the catalogue did not parse", [bad]
    n = len(policy.derive_bounds(rows))
    return n, f"{n} loop bound and deadline row(s)", policy.check_direction(rows)


def check_head(repo):
    """True where HEAD names a commit in `repo`: before the first commit there is no HEAD to grade."""
    return bool((policy.run_git(repo, "rev-parse", "--verify", "-q", "HEAD^{commit}") or "").strip())


def arm_on_invalid(repo, kit):
    """The `policy.py check` verdict over the repository's HEAD, the candidate a push lands: its
    Refusal, an invalid policy file with no fallback, is the one finding (TOOL-dGroundRules-4). A HEAD
    that names no commit, or one holding no policy file, grades nothing and is announced
    (TOOL-dGroundRules-21 S15)."""
    if not check_head(repo):
        return None, "HEAD names no commit, so no policy file is committed to check", []
    try:
        line = policy.check_revision(repo, "HEAD")
    except policy.Refusal as exc:
        return 1, f"{POLICY_REL} at HEAD", [(f"{exc.path}:{exc.line}", exc.why)]
    line = line.removeprefix("policy: check · ")
    return (None if " is absent at " in line else 1), line, []


# ---- the JSON mirror (TOOL-dGroundRules-5) ------------------------------------------------------

MIRROR_FILE = tuple(policy.MIRROR_REL.split("/"))
# The reader and what `validate` reads beside it: the caps module and its census (TOOL-dGroundRules-9), and
# the presets' module, which it imports for every file (TOOL-dSteadyHold-9). Every kit copy that runs the
# reader carries all four. A mirror kit copy carries the preset store too: a stale read falls through to
# the copy's shim, whose reader refuses a file naming a preset with no store (KICK-dKeptSession-49 S3).
READER_FILES = ("policy.py", "budgets.py", budgets.CENSUS, "presets.py")
MIRROR_KIT_FILES = (*READER_FILES, "policy-mirror.js", "policy-shim.sh", presets.STORE)
CODE_PATHSPECS = ("*.js", "*.mjs", "*.cjs", "*.py", "*.sh", ".githooks/*")
MIRROR_REMEDY = "run: python <this kit>/policy.py mirror --write"


def arm_mirror_parity(repo, kit):
    """The working-tree mirror against `policy.render_mirror(repo, "HEAD")`: a mirror that differs,
    named by its first difference, or one absent where HEAD carries the policy file or a mirror. An
    absent mirror where HEAD carries neither, which nothing in an adopter writes before its first
    landing, or a HEAD that names no commit, is announced and grades nothing (TOOL-dGroundRules-21
    S15). A render the reader refuses is the one finding."""
    path = Path(repo, *MIRROR_FILE)
    if not check_head(repo):
        return None, "HEAD names no commit, so no mirror is rendered to compare", []
    carried = [rel for rel in (POLICY_REL, policy.MIRROR_REL)
               if (policy.run_git(repo, "cat-file", "-e", f"HEAD:{rel}") is not None)]
    if not path.is_file() and not carried:
        return None, f"HEAD carries neither {POLICY_REL} nor {policy.MIRROR_REL}, so no landing has rendered one", []
    try:
        want = policy.render_mirror(repo, "HEAD")
    except policy.Refusal as exc:
        return 1, f"{policy.MIRROR_REL} against its render at HEAD", [(f"{exc.path}:{exc.line}", exc.why)]
    drift = policy.check_mirror_text(want, path.read_bytes() if path.is_file() else None)
    n = len(json.loads(want)["keys"])
    population = f"{n} key(s) of {policy.MIRROR_REL} against its render at HEAD"
    if drift is None:
        return n, population, []
    if drift == "absent":
        return n, population, [(policy.MIRROR_REL, f"absent; {MIRROR_REMEDY}")]
    return n, population, [(drift, f"differs from the render at HEAD; {MIRROR_REMEDY}")]


def render_get(value):
    """A value as `policy.py get` prints it: a string as itself, a list one member per line."""
    return "".join((v if isinstance(v, str) else policy.render_toml_value(v)) + "\n"
                   for v in (value if isinstance(value, list) else [value]))


def arm_mirror_landed(repo, kit):
    """For each key the policy file at the landed revision L sets, the helper's CLI, `node
    policy-mirror.js get <key> --repo <repo>`, one call per key, against the reader's `resolve` at L
    as `get` prints it: a value the two answer differently, or one refusing where the other answers,
    is a finding. A landed revision that does not resolve is announced, and one whose policy file
    sets no key is a population of 0, announced by its `empty` (TOOL-dGroundRules-25 S26)."""
    try:
        sha, _how = policy.derive_landed_revision(repo)
    except policy.Refusal as exc:  # announced: no landing yet is legal (TOOL-dGroundRules-25 S26)
        return None, f"no landed revision: {exc.why}", []
    try:
        text = policy.read_policy_text(repo, sha)
        keys = sorted(policy.render_dotted(p) for p in policy.parse_policy(text)) if text is not None else []
    except policy.Refusal as exc:
        return 0, f"no landed revision: {exc.why}", []
    except tomllib.TOMLDecodeError:
        return 0, f"{POLICY_REL} at {sha[:8]} is not TOML, so it sets no key to compare", []
    out = []
    for key in keys:
        try:
            want = (0, render_get(policy.resolve(key, repo).value))
        except policy.Refusal as exc:
            want = (2, str(exc))
        try:
            p = subprocess.run(["node", str(Path(kit) / "policy-mirror.js"), "get", key, "--repo", str(repo)],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            got = (p.returncode, p.stdout.replace("\r", "") if p.returncode == 0 else p.stderr.strip())
        except OSError as exc:
            got = (None, f"node did not run: {exc}")
        if got[0] != want[0] or (want[0] == 0 and got[1] != want[1]):
            out.append((key, f"the helper answers {got[1].strip()!r} (exit {got[0]}), the reader {want[1].strip()!r} (exit {want[0]})"))
    return len(keys), f"{len(keys)} key(s) the policy file sets at {sha[:8]}, the helper against the reader", out


def read_memory_root(repo):
    """MEMORY_ROOT from the repository's `.memory-tree.conf`, else `memory`."""
    try:
        text = Path(repo, ".memory-tree.conf").read_text(encoding="utf-8")
    except OSError:
        return "memory"
    m = re.search(r'^\s*MEMORY_ROOT\s*=\s*"?([^"#\s]+)"?', text, flags=re.M)
    return m[1].strip("/") if m else "memory"


def arm_legacy_homes(repo, kit):
    """Each report `policy.py lists --check` makes on the legacy-homes list (TOOL-dGroundRules-7): the
    rows derived from the repository's legacy policy homes graded against the `legacy-homes` ledger
    population by the baseline ledger factory, its base included (TOOL-dWitnessedBar-20 S5). A
    Refusal, an unreadable house file or a refused registration, is the one finding. The arm grades
    only where `check_legacy_graded` holds: the census answers `source`, gov's govkit registry
    registers the population and its home holds the file, `memory/project/legacy-homes.txt` on gov's
    tree, which the `legacy-homes-present` case holds registered. Everywhere else it grades nothing
    and says so: the list is gov's own and no install holds it, and wherever `derive_census_tree`
    answers `adopter` or `invalid` (TOOL-dGroundRules-32 S11), a list at the installed kit's directory
    included, an adopter's list cannot hold gov's rows, so grading one would red every adopter
    (TOOL-dGroundRules-25 S11). A source-mode receipt, gov's own, is read as no receipt is
    (TOOL-dSafePassage-103). A receipt that does not read, one whose `mode` is `source` with no
    registry beside it, or two registries, is the one finding."""
    try:
        graded = policy.check_legacy_graded(repo, kit)
    except policy.Refusal as exc:
        return 0, "the tree under test did not derive", [(exc.path, exc.why)]
    if not graded:
        return None, policy.LEGACY_WITHHELD, []
    try:
        reports, notes, rows, _refused = policy.check_legacy_homes(repo, kit)
    except policy.Refusal as exc:
        return 0, "the legacy homes were not graded", [(f"{exc.path}:{exc.line}", exc.why)]
    population = " · ".join([f"{len(rows)} row(s) derived from the legacy homes", *notes])
    return len(rows), population, [("legacy homes", r) for r in reports]


# ---- reader coverage (TOOL-dGroundRules-8) -----------------------------------------------------

# The files a call shape reads: Python and JavaScript (TOOL-aDeferredReader-3 S1).
CALL_SUFFIXES = (".py", ".js", ".mjs", ".cjs")
# The reader shapes, one row per consumer shape: (the files the row reads, a suffix or a directory
# ending `/`, and its pattern). Group 2 is the key text the call passes; a new shape is one row.
READER_SHAPES = (
    # a call whose first argument is the key as a string literal: resolve("k"), mirror.get('k'), and
    # a literal holding the other quotes inside it, resolve(f'budgets."{cap}"') (TOOL-dGroundRules-21 S27)
    (CALL_SUFFIXES,
     re.compile(r"[A-Za-z_$][\w$]*\([ \t]*(?:[fFrRbB]{1,2})?(['\"`])((?:(?!\1)[^\n\\])*)\1")),
    # a key joined around a name inside a quoted segment: resolve('budgets."' + name + '"'), read as
    # `budgets."{name}"` (S27)
    (CALL_SUFFIXES,
     re.compile(r"[A-Za-z_$][\w$]*\([ \t]*(['\"])([^'\"\n]*\.\")\1[ \t]*\+[ \t]*([A-Za-z_$][\w$.]*)[ \t]*\+[ \t]*(['\"])\"\4")),
    # the reader CLI's get, by policy.py or the kit's shell shim: policy.py get k, "$kit/policy-shim.sh" get "k" | ...
    ((".sh", ".githooks/"),
     re.compile(r"policy(?:\.py|-shim\.sh)[\"']?[ \t]+get[ \t]+([\"']?)([^\s'\"]+?)\1(?=[ \t;)|&]|$)")),
    # a key passed by a bound name: resolve(KEY), read(root, resolve(root, KEY)), f(rev=KEY) and
    # require(helper).readPolicy(KEY, ...), each argument a name MODULE_CONSTANT, LOCAL_BINDING or
    # FOR_BINDING binds in the same file. The name opens after no word character, `$` or `.`, or
    # right after `).`. Zero-width, so an outer call never consumes an inner call's name; `args` runs
    # to the first `(`, `)` or end of line (TOOL-dLandedOwners-2, TOOL-aDeferredReader-3 S1)
    (CALL_SUFFIXES,
     re.compile(r"(?:(?<![\w$.])|(?<=\)\.))(?=[A-Za-z_][\w.]*\((?P<args>[^()\n]*))")),
    # the reader CLI's get in an argv list, its key the name of a module constant: [sys.executable,
    # str(policy), "get", KEY], as history_store.py and template_cache.py read theirs (KICK-dKeptSession-80)
    ((".py",),
     re.compile(r"[\"']get[\"'][ \t]*,[ \t]*(?P<args>[A-Za-z_]\w*)")),
    # the same argv list with the key a string literal: ["get", "orient.budget"], as runlog.py reads it
    ((".py",),
     re.compile(r"[\"']get[\"'][ \t]*,[ \t]*(['\"])((?:(?!\1)[^\n\\])*)\1")),
)
# a module constant: a column-0 line binding one name to one string literal, `KEY = "flow.adapt"` or
# JavaScript's `const KEY = 'flow.adapt';`, an optional `#` or `//` comment after it; group 1 the
# name, group 3 the literal's text (TOOL-dLandedOwners-2, TOOL-aDeferredReader-3 S2)
MODULE_CONSTANT = re.compile(
    r"^(?:const[ \t]+)?([A-Za-z_]\w*)[ \t]*=[ \t]*(['\"])((?:(?!\2)[^\n\\])*)\2[ \t]*;?[ \t]*(?:(?:#|//).*)?$", re.M)
# a Python local: an indented line binding one name to one string literal, which may carry an `f`, `r`
# or `b` prefix, or to the literal joined with a name, `source = "roles.effort." + slot`, an optional
# `#` comment after it; group 1 the name, group 3 the literal's text, group 4 the joined name
# (TOOL-aDeferredReader-3 S3)
LOCAL_BINDING = re.compile(
    r"^[ \t]+([A-Za-z_]\w*)[ \t]*=[ \t]*(?:[fFrRbB]{1,2})?(['\"])((?:(?!\2)[^\n\\])*)\2"
    r"(?:[ \t]*\+[ \t]*([A-Za-z_]\w*))?[ \t]*(?:#.*)?$", re.M)
# a Python `for name in (...):` over one line's tuple; group 1 the name, group 2 the tuple's inside,
# whose every string literal the name binds (TOOL-aDeferredReader-3 S4)
FOR_BINDING = re.compile(r"^[ \t]*for[ \t]+([A-Za-z_]\w*)[ \t]+in[ \t]*\(([^()\n]*)\)[ \t]*:", re.M)
# a Python call opening on a `%s` template of a dotted key, `read("release.env.%s.%s" % (segment, fact), root)`: which
# files `scan_template_keys` parses, the parse itself being what reads the call (DEPL-dShippedRelease-170)
TEMPLATE_CALL = re.compile(r"\(\s*(['\"])[\w.*<>-]*%s[\w.%*<>-]*\1\s*%")
READER_SKIPPED = re.compile(r"(?:^|/)(?:[^/]*\.test\.(?:sh|js)|selftest[^/]*\.py|test_[^/]*\.py)$")
# a `*` or `<name>` segment: a quoted segment, which may hold `.` and an interpolated name, or one
# run of no quote, space, `.`, `(` or `)` (TOOL-dGroundRules-21 S27)
PATTERN_SEGMENT = r"(?:\"[^\"\n]*\"|[^'\"`\s.()]+)"
# The memory-tree modules the run-record half of `derive_landed_builds` loads beside `tree_lib`:
# `design_lib` because `gen_build_index` imports it at module scope (TOOL-dLandedOwners-1).
RUN_READER_MODULES = ("gen_build_index", "backlog", "row_grammar", "design_lib")
RUN_RECORD = re.compile(r"^RUN(?:\.LANDED\.[0-9a-f]{8})?\.md$")  # a build's run record, live or rotated
# The authored list of keys read only outside the scanned code, in this kit's directory and withheld
# from installs by its kit.toml (TOOL-dLandedOwners-3 S1).
UNSCANNED_LIST = "unscanned-readers.txt"
CARRIED_KEY_NODE = "policy-key"  # the design view's node namespace for a catalogue key (TOOL-aDeferredReader-1)
LIVE_TOKENS = ("OPEN", "SPECCED", "INPROGRESS", "BLOCKED")  # a unit still to be built (TOOL-aPunctualDriver-4)


def load_or_refuse(load, kit=KIT):
    """`load(kit)`, a LookupError or ImportError the Refusal naming where the resolver looked
    (TOOL-dGroundRules-21 S26, TOOL-aDeferredReader-1 S2)."""
    try:
        return load(kit)
    except (LookupError, ImportError) as exc:
        raise policy.Refusal("kit.toml", 0, f"requires memory-tree, which does not resolve: {exc}") from None


def load_tree_lib_or_refuse(kit=KIT):
    """`load_tree_lib(kit)`, its miss a Refusal naming where the resolver looked (TOOL-dGroundRules-21 S26)."""
    return load_or_refuse(load_tree_lib, kit)


def read_spec_token(tree_lib, text):
    """The token of the status header in `text`'s first five unfenced lines, else None: the rule
    gen_build_index.parse_spec_head owns, so a spec's status has one reading (TOOL-aDeferredReader-1 S6).
    The five-line bound is spelled here and there, and no gate compares the two."""
    return next((m["token"] for m in map(tree_lib.HDR_RE.match, list(tree_lib.unfenced(text))[:5]) if m), None)


def read_key_carriers(repo, owner, kit=KIT):
    """-> {key: {path: token}} over the tracked spec files of the owner's spec folder, read from disk:
    each `**Carries:** node:policy-key.<key>` binding outside a fence, read by `design_lib` with
    `strict=False`, so a malformed line carries nothing, and each spec's status token by
    `read_spec_token`. A tracked spec the working tree lacks carries nothing. A memory-tree kit that
    does not resolve, or a failed `ls-files`, is a Refusal (TOOL-aDeferredReader-1 S2)."""
    tree_lib = load_or_refuse(load_tree_lib, kit)
    design_lib = load_or_refuse(policy.load_design_lib, kit)
    root = read_memory_root(repo)
    is_spec = design_lib.build_spec_file_re(root).fullmatch
    paths = read_git_or_refuse(repo, "--literal-pathspecs", "ls-files", "-z", "--", f"{root}/builds/{owner}/spec/")
    carriers, prefix = {}, CARRIED_KEY_NODE + "."
    for p in (p for p in paths.split("\0") if p and is_spec(p)):
        try:
            text = Path(repo, p).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        token = read_spec_token(tree_lib, text)
        for b in design_lib.parse_binding_lines(text, p, strict=False):
            if b["kind"] == "carries" and (b["node"] or "").startswith(prefix):
                carriers.setdefault(b["node"][len(prefix):], {})[p] = token
    return carriers


def load_run_readers(kit=KIT):
    """-> (gen_build_index, backlog, row_grammar) from the memory-tree kit `resolve_kit_dir` finds from
    `kit`. The directory must hold `<module>.py` for each of RUN_READER_MODULES before anything is
    imported, since an import answers from `sys.modules` or from anywhere on the import path and so
    never misses in a process that loaded them once. A missing file, or an import that fails, is the
    Refusal `load_tree_lib`'s miss raises (TOOL-dLandedOwners-1 S4)."""
    try:
        lib = resolve_kit_dir("memory-tree", "tree_lib.py", kit)
        absent = [m for m in RUN_READER_MODULES if not Path(lib, f"{m}.py").is_file()]
        if absent:
            raise LookupError(f"{Path(lib).as_posix()} holds no {absent[0]}.py")
        if str(lib) not in sys.path:
            sys.path.insert(0, str(lib))
        import backlog
        import gen_build_index
        import row_grammar
    except (LookupError, ImportError) as exc:
        raise policy.Refusal("kit.toml", 0, f"requires memory-tree, which does not resolve: {exc}") from None
    return gen_build_index, backlog, row_grammar


def read_run_base(text):
    """The first `base:` value of a run record's `## Run facts` section, else None."""
    section = text.split("\n## Run facts", 1)[1].split("\n## ", 1)[0] if "\n## Run facts" in text else ""
    m = re.search(r"^base:[ \t]*(.*?)[ \t]*$", section, flags=re.M)
    return (m[1] or None) if m else None


def derive_run_kind(repo, build, base, conf, families, readers):
    """-> "spec" or "build": README rule 1 at `base`, a commit the caller has resolved, as the
    dClosedLoop instrument's `derive_run_kind` and `unattended.sh#check_spec_run` read it. "spec" when
    `<memory root>/builds/<build>/BACKLOG.md` holds an id-led row whose id's slug is `build` and no
    status row disposes of that id, AND the README's `roster:units` pair holds a row whose first id no
    spec under the build's `spec/` defines; else "build". `conf` is the memory-tree conf as parsed,
    `families` its prefixes. `readers` is `(tree_lib, gen_build_index, backlog, row_grammar)`, the
    modules the caller loaded from its own kit root; this function resolves no kit, so the caller's
    root is the only one read (TOOL-dLandedOwners-4 S1). A git read that fails is a Refusal naming it
    (TOOL-dLandedOwners-1 S3)."""
    tree_lib, gbi, backlog, row_grammar = readers
    m = conf["MEMORY_ROOT"].strip("/")
    folder = f"{m}/builds/{build}"
    try:
        listed = tree_lib.read_git_output(repo, ("ls-tree", "-r", "--name-only", base, "--", f"{folder}/spec/"))
        specs = [p for p in listed.decode("utf-8", "replace").split("\n") if p.endswith(".md")]
        texts = tree_lib.read_blobs_at(repo, [(base, p) for p in (f"{folder}/README.md", f"{folder}/BACKLOG.md", *specs)])
    except OSError as exc:
        raise policy.Refusal(".memory-tree.conf", 0, f"the run base {base[:8]} of {build} does not read: {exc}") from None
    try:
        rowre, grammar = row_grammar.derive_row_re(conf), backlog.build_grammar(families)
        id_re = gbi.build_roster_id_re(set(families))
    except (gbi.Problem, row_grammar.Problem) as exc:
        raise policy.Refusal(".memory-tree.conf", 0, str(exc)) from None
    asks, disposed = [], set()
    for ln in (texts[(base, f"{folder}/BACKLOG.md")] or "").split("\n"):
        hit = rowre.match(ln)
        if hit:
            asks.append(hit[1])
            continue
        row = backlog.extract_row(ln, grammar)
        if row is not None and row.cls == "status" and row.verb in tree_lib.TERMINAL:
            disposed.add(row.target)
    # Each open ask's slug is the id parser's, any family, under the default tree's slug class the row
    # regex bound; an ask id the parser refuses matches no build (TOOL-dTotalRecall-45 S5).
    parse_id_parts, homed = backlog.load_id_grammar().parse_id_parts, False
    for a in asks:
        if a in disposed:
            continue
        try:
            homed = parse_id_parts(a, None, alt=backlog.ANY_FAMILY)[1] == build
        except ValueError:
            continue
        if homed:
            break
    if not homed:
        return "build"
    roster, inside = [], False
    for ln in (texts[(base, f"{folder}/README.md")] or "").split("\n"):
        if ln.strip() == gbi.PLAN_OPEN:
            inside = True
        elif ln.strip() == gbi.PLAN_CLOSE:
            break
        elif inside and ln.startswith("|"):
            ids = gbi.extract_roster_ids(ln, id_re)
            if ids:
                roster.append(ids[0][0])
    hits = (tree_lib.parse_spec_h1(p, texts[(base, p)] or "", m, families) for p in specs)
    defined = {h[1] for h in hits if h}
    return "spec" if any(u not in defined for u in roster) else "build"


def derive_landed_builds(repo, builds, kit=KIT):
    """-> the members of `builds` landed at the landed revision L `policy.py get` reads, the memory root
    and FAMILIES read from L's `.memory-tree.conf` (TOOL-dLandedOwners-1). A build has landed when
    either half holds. (1) Its folder `<memory root>/builds/<build>/spec/` holds at least one spec and
    every spec's status header carries a token in tree_lib's TERMINAL. (2) For a build (1) leaves
    unlanded that holds a run record at L, `RUN.md` or a rotated `RUN.LANDED.<8 hex>.md`: one record's
    `base:` names a commit, `derive_run_kind` answers "build" there, and a merge on L's first-parent
    history touches the build's `RUN.md` with the `RUN.md` at that merge carrying the same base, the
    dTrackedAtlas build-state instrument's landing. An empty `builds` answers `set()` with no git call.
    The landed revision's Refusal passes through; `tree_lib` is reached through the inlined
    `resolve_kit_dir` from `kit`, so a miss is a Refusal naming where the resolver looked, never "no
    build landed" (TOOL-dGroundRules-21 S26), and half 2 refuses as `load_run_readers` does. Both loads
    run once per call, from `kit`, and half 2 hands the four modules to every `derive_run_kind` call
    (TOOL-dLandedOwners-4 S1). A git read that fails, or a conf declaring no FAMILIES when half 2 runs,
    is a Refusal naming it.

    It does not see a landing this clone has not fetched; it reads a merge touching RUN.md with a run's
    base for another reason as that run's landing; it lists no record rotated outside the driver; and
    under BACKLOG_MODE="shards" no build folder holds a BACKLOG, so every run reads build-kind."""
    builds = sorted({str(b) for b in builds})
    if not builds:  # an ls-tree with no pathspec would list the whole revision
        return set()
    sha, _how = policy.derive_landed_revision(repo)
    tree_lib = load_tree_lib_or_refuse(kit)
    try:
        text = tree_lib.read_blobs_at(repo, [(sha, ".memory-tree.conf")])[(sha, ".memory-tree.conf")]
        conf = tree_lib.parse_conf(text or "", {"MEMORY_ROOT": "memory", "FAMILIES": ""})
        root = conf["MEMORY_ROOT"].strip("/")
        listed = tree_lib.read_git_output(repo, ("ls-tree", "-r", "--name-only", sha, "--",
                                                 *(f"{root}/builds/{b}/spec/" for b in builds)))
        specs = [p for p in listed.decode("utf-8", "replace").split("\n") if p.endswith(".md")]
        texts = tree_lib.read_blobs_at(repo, [(sha, p) for p in specs])
        landed = set()
        for b in builds:
            mine = [p for p in specs if p.startswith(f"{root}/builds/{b}/spec/")]
            tokens = [read_spec_token(tree_lib, texts[(sha, p)] or "") for p in mine]
            if tokens and all(t in tree_lib.TERMINAL for t in tokens):
                landed.add(b)
        rest = [b for b in builds if b not in landed]
        listed = tree_lib.read_git_output(repo, ("ls-tree", "--name-only", sha, "--",
                                                 *(f"{root}/builds/{b}/" for b in rest))) if rest else b""
        runs = [p for p in listed.decode("utf-8", "replace").split("\n") if RUN_RECORD.match(p.rsplit("/", 1)[-1])]
        if not runs:
            return landed
        gbi, backlog, row_grammar = load_run_readers(kit)
        try:
            families = row_grammar.derive_families(conf)
        except row_grammar.Problem as exc:
            raise policy.Refusal(".memory-tree.conf", 0, f"the run records at {sha[:8]} cannot be read: {exc}") from None
        records = tree_lib.read_blobs_at(repo, [(sha, p) for p in runs])
        bases = {}  # build -> the bases its run records carry
        for p in runs:
            base = read_run_base(records[(sha, p)] or "")
            if base:
                bases.setdefault(p.split("/")[-2], set()).add(base)
        merges = {b: tree_lib.read_git_output(repo, ("log", "--first-parent", "--merges", "--format=%H", sha, "--",
                                                     f"{root}/builds/{b}/RUN.md")).decode("utf-8").split()
                  for b in bases}
        at = tree_lib.read_blobs_at(repo, [(h, f"{root}/builds/{b}/RUN.md") for b in merges for h in merges[b]])
        landing = {b: bases[b] & {read_run_base(at[(h, f"{root}/builds/{b}/RUN.md")] or "") for h in merges[b]}
                   for b in merges}  # build -> each run base a landing merge's RUN.md carries
        wanted = sorted(set().union(*landing.values()))
        # a base that names no commit lands nothing: unchecked, its README would read empty and answer "build"
        found = tree_lib.read_git_output(repo, ("cat-file", "--batch-check"),
                                         "".join(f"{x}^{{commit}}\n" for x in wanted).encode("utf-8")) if wanted else b""
        commits = {x for x, ln in zip(wanted, found.decode("utf-8", "replace").split("\n"))
                   if ln.split(" ")[1:2] == ["commit"]}
    except OSError as exc:
        raise policy.Refusal(".memory-tree.conf", 0, f"the landed builds at {sha[:8]} do not read: {exc}") from None
    readers = (tree_lib, gbi, backlog, row_grammar)  # loaded once above, from `kit`
    for b in sorted(landing):
        if any(derive_run_kind(repo, b, x, conf, families, readers) == "build" for x in sorted(landing[b] & commits)):
            landed.add(b)
    return landed


def derive_landed_owners(repo, kit=KIT):
    """-> the catalogue owners whose build has landed: `derive_landed_builds` over the catalogue's
    owners, its Refusals passing through (TOOL-dLandedOwners-1 S2)."""
    rows = policy.load_catalogue(kit)
    return derive_landed_builds(repo, {str(r["owner"]) for r in rows if r.get("owner")}, kit)


def read_git_or_refuse(repo, *args):
    """-> git's stdout for `args` run in `repo`, by `policy.run_git`; where that answers None, a
    non-zero exit or an OSError, a Refusal naming the read, so reader coverage never grades a tree it
    could not list. Empty output is valid and returned as it is (TOOL-dLandedOwners-4 S7)."""
    out = policy.run_git(repo, *args)
    if out is None:
        raise policy.Refusal(Path(repo).as_posix(), 0,
                             f"git {' '.join(args)} failed, so reader coverage cannot read the tree")
    return out


def derive_scanned_files(repo, kit=KIT):
    """-> the tracked paths of `repo` the reader scan opens: `git ls-files` over CODE_PATHSPECS with a
    READER_SHAPES row's suffix or under its directory, outside the memory root and `help/`, never a
    `*.test.sh`, `*.test.js`, `selftest*.py` or `test_*.py`, nor this module at `kit`'s path, whose
    fixtures name keys without consuming them. The one file selection `scan_reader_keys` reads and a
    declared row's path is judged against (TOOL-dLandedOwners-3 S4). Both git reads go through
    `read_git_or_refuse`, so a failed one is a Refusal (TOOL-dLandedOwners-4 S7)."""
    own = read_git_or_refuse(kit, "rev-parse", "--show-prefix").strip() + Path(__file__).name
    skip = (read_memory_root(repo) + "/", "help/")
    return [f for f in read_git_or_refuse(repo, "ls-files", "-z", "--", *CODE_PATHSPECS).split("\0")
            if f and not f.startswith(skip) and f != own and not READER_SKIPPED.search(f)
            and any(any(f.startswith(p) if p.endswith("/") else f.endswith(p) for p in files)
                    for files, _rx in READER_SHAPES)]


def derive_name_texts(name, fn, calls, seen=()):
    """-> every string literal the calls of one file pass to `fn` as its parameter `name`, through a caller that passes a
    parameter of its own on. `calls` is (the function holding the call or None, the call); a name that is no parameter, an
    argument that is neither a literal nor such a name, and a call in another file answer nothing."""
    params = [a.arg for a in (*fn.args.posonlyargs, *fn.args.args)] if fn else []
    params = params[1:] if params[:1] in (["self"], ["cls"]) else params
    if name not in params or (fn.name, name) in seen:
        return set()
    at, texts = params.index(name), set()
    for caller, call in calls:
        if getattr(call.func, "id", getattr(call.func, "attr", None)) != fn.name:
            continue
        arg = call.args[at] if at < len(call.args) else next((k.value for k in call.keywords if k.arg == name), None)
        if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
            texts.add(arg.value)
        elif isinstance(arg, ast.Name):
            texts |= derive_name_texts(arg.id, caller, calls, (*seen, (fn.name, name)))
    return texts


def scan_template_keys(text):
    """-> every key text the calls of the Python source `text` build with a `%s` template as their first argument
    (DEPL-dShippedRelease-170). The template's fixed parts are read as they stand. A hole filled by a parameter
    reads as each literal `derive_name_texts` finds passed to it, `release.env.{segment}.engine` say, and any other hole as
    `{name}`, which `check_key_read` takes for a `<name>` segment and never for a fixed one: so a key whose last part no
    call passes stays unread. Source that does not parse answers nothing."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return set()
    held = {}  # id of a call -> the innermost function holding it, an outer function being walked first
    for fn in ast.walk(tree):
        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            held.update((id(c), fn) for c in ast.walk(fn) if isinstance(c, ast.Call))
    calls = [(held.get(id(c)), c) for c in ast.walk(tree) if isinstance(c, ast.Call)]
    spelled = set()
    for fn, call in calls:
        key = call.args[0] if call.args else None
        if not (isinstance(key, ast.BinOp) and isinstance(key.op, ast.Mod) and isinstance(key.left, ast.Constant)
                and isinstance(key.left.value, str)):
            continue
        parts = key.left.value.split("%s")
        holes = key.right.elts if isinstance(key.right, ast.Tuple) else [key.right]
        if len(holes) != len(parts) - 1 or "%" in "".join(parts):
            continue
        texts = {parts[0]}
        for hole, part in zip(holes, parts[1:]):
            name = getattr(hole, "id", "")
            fills = {hole.value} if isinstance(hole, ast.Constant) else derive_name_texts(name, fn, calls) or {"{" + name + "}"}
            texts = {f"{t}{fill}{part}" for t in texts for fill in fills}
        spelled |= texts
    return spelled


def scan_reader_keys(repo, kit=KIT):
    """-> every key text a call of READER_SHAPES passes in the tracked code of `repo`, read from disk,
    in each file `derive_scanned_files` selects. A line opening `#` or `//` is a comment. A row
    naming an `args` group reads each argument that is a name, or `<keyword>=<name>`, as every text
    a binding gives that name in the same file, never its own match (TOOL-dLandedOwners-2):
    MODULE_CONSTANT in a CALL_SUFFIXES file, and in a `.py` file LOCAL_BINDING, a joined local
    spelled `text{name}`, and FOR_BINDING, each literal of its tuple (TOOL-aDeferredReader-3). A
    binding answers every call in its file, whichever function holds either. A `.py` file where TEMPLATE_CALL
    matches is parsed, and adds what `scan_template_keys` reads (DEPL-dShippedRelease-170)."""
    spelled = set()
    for f in derive_scanned_files(repo, kit):
        shapes = [rx for files, rx in READER_SHAPES
                  if any(f.startswith(p) if p.endswith("/") else f.endswith(p) for p in files)]
        try:
            text = Path(repo, f).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        consts = {}  # name -> every text a binding gives it in this file
        if f.endswith(CALL_SUFFIXES):
            for m in MODULE_CONSTANT.finditer(text):
                consts.setdefault(m[1], set()).add(m[3])
        if f.endswith(".py"):
            for m in LOCAL_BINDING.finditer(text):
                consts.setdefault(m[1], set()).add(m[3] + ("{" + m[4] + "}" if m[4] else ""))
            for m in FOR_BINDING.finditer(text):
                consts.setdefault(m[1], set()).update(t for _q, t in re.findall(r"(['\"])((?:(?!\1)[^\n\\])*)\1", m[2]))
            if TEMPLATE_CALL.search(text):
                spelled |= scan_template_keys(text)
        for line in text.splitlines():
            if line.lstrip().startswith(("#", "//")):
                continue
            for rx in shapes:
                for m in rx.finditer(line):
                    if "args" in m.re.groupindex:
                        for piece in m["args"].split(","):
                            # a name, or `<keyword>=<name>`; group 1 the name
                            arg = re.fullmatch(r"(?:[A-Za-z_]\w*[ \t]*=[ \t]*)?([A-Za-z_]\w*)", piece.strip())
                            spelled.update(consts.get(arg[1], ()) if arg else ())
                    else:  # a joined key's text is its literal with the name spliced in as `{name}"`
                        spelled.add(m[2] + ("{" + m[3] + "}\"" if m.re.groups == 4 else ""))
    return spelled


def check_key_read(key, spelled, names):
    """True when a spelled key text reads catalogue key `key`: the key itself, or, for a key holding
    a `*` or `<name>` segment, a text that spells it with each such segment one PATTERN_SEGMENT run
    and that is no other catalogue key of `names`."""
    if key in spelled:
        return True
    segs = key.split(".")
    if not any(s == "*" or (s.startswith("<") and s.endswith(">")) for s in segs):
        return False
    rx = re.compile(r"\.".join(PATTERN_SEGMENT if s == "*" or (s.startswith("<") and s.endswith(">"))
                               else re.escape(s) for s in segs))
    return any(s not in names and rx.fullmatch(s) for s in spelled)


def read_unscanned_readers(kit, names):
    """-> ({key: (line, path, reason)}, [finding]) from UNSCANNED_LIST in `kit`'s directory, the
    authored rows `<key> <path> <reason>` of a key whose consumer sits outside the code the reader
    scan reads (TOOL-dLandedOwners-3 S2). A line opening `#` and a blank line are skipped; a row is
    split on its first two runs of whitespace, the reason the rest of the line. An absent list is no
    rows and no finding. A line that is not a row, a key no catalogue row of `names` names, and a key
    on a second row are each one finding naming the line; the first row of a key is the one kept."""
    path = Path(kit, UNSCANNED_LIST)
    if not path.is_file():
        return {}, []
    rows, findings = {}, []
    for n, line in enumerate(path.read_text(encoding="utf-8-sig", errors="replace").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        cells = line.split(None, 2)
        at = f"reader coverage: {UNSCANNED_LIST}:{n}"
        if len(cells) < 3 or not cells[2].strip():
            findings.append(f"{at} is not a row: a row is <key> <path> <reason>")
        elif cells[0] not in names:
            findings.append(f"{at} names {cells[0]}, which no catalogue row names")
        elif cells[0] in rows:
            findings.append(f"{at} declares {cells[0]} a second time, first at line {rows[cells[0]][0]}")
        else:
            rows[cells[0]] = (n, cells[1], cells[2].strip())
    return rows, findings


def read_added_keys(repo, kit=KIT):
    """-> (rows, base, why): the catalogue rows of `kit` the branch adds over `policy.resolve_compare_base`,
    the working tree included, and the base's sha; `why` is None, or the reason nothing was compared, with
    no rows (TOOL-aPunctualDriver-4 S1). A row is added where the catalogue at the kit's own path in the
    base lacks its key and its owner has a tracked spec in `repo`. A kit update in an adopter adds keys whose
    owners are gov's builds, so none is graded there. Nor is a key whose owner is misspelled."""
    with policy.run_without_git_env():
        base, why = policy.resolve_compare_base(repo)
    if base is None:
        return [], None, why
    prefix = policy.run_git(kit, "rev-parse", "--show-prefix")
    if prefix is None:
        return [], base, "this kit sits in no git repository"
    path = prefix.strip() + policy.CATALOGUE
    try:
        text = policy.read_blob_at(repo, base, path)
        held = None if text is None else {str(r.get("name")) for r in tomllib.loads(text).get("key", [])}
    except (ValueError, AttributeError, TypeError) as exc:  # not UTF-8, not TOML, or no list of tables
        return [], base, f"{path} at {base[:8]} does not parse: {' '.join(str(exc).split())}"
    if held is None:
        return [], base, f"{base[:8]} holds no {path}"
    rows = [r for r in policy.load_catalogue(kit) if r.get("owner") and str(r.get("name")) not in held]
    if not rows:  # an ls-files with no pathspec would list the whole tree
        return [], base, None
    root = read_memory_root(repo)
    is_spec = load_or_refuse(policy.load_design_lib, kit).build_spec_file_re(root).fullmatch
    listed = read_git_or_refuse(repo, "--literal-pathspecs", "ls-files", "-z", "--",
                                *sorted({f"{root}/builds/{r['owner']}/spec/" for r in rows}))
    specced = {p[len(root) + len("/builds/"):].split("/", 1)[0] for p in listed.split("\0") if p and is_spec(p)}
    return [r for r in rows if r["owner"] in specced], base, None


def derive_live_readers(repo, held, kit=KIT):
    """-> the sorted paths of `held`, one key's `{path: token}` from `read_key_carriers`, that name a unit
    which will ship the key's reader: its token is one of LIVE_TOKENS, and its Files touched declares a
    path and neither the catalogue nor a directory above it. A pass that adds a key declares the
    catalogue, so its own spec never answers for its key (TOOL-aPunctualDriver-4 S2)."""
    design_lib = load_or_refuse(policy.load_design_lib, kit)
    catalogue = read_git_or_refuse(kit, "rev-parse", "--show-prefix").strip() + policy.CATALOGUE
    live = []
    for p in sorted(p for p, token in held.items() if token in LIVE_TOKENS):
        try:
            words = design_lib.read_spec_writes(Path(repo, p).read_text(encoding="utf-8", errors="replace"))
        except OSError:
            continue
        paths = [posixpath.normpath(w) for w in words or () if "/" in w or re.search(r"\.[A-Za-z0-9]+$", w)]
        if paths and not any(w in (".", catalogue) or catalogue.startswith(w + "/") or fnmatch.fnmatchcase(catalogue, w)
                             for w in paths):
            live.append(p)
    return live


def check_reader_coverage(repo, landed=None, kit=KIT):
    """-> (the count of keys graded, one finding per graded key with no reader): a key is graded when
    its catalogue owner has landed, `derive_landed_owners` unless `landed` names the set, or when
    `read_added_keys` says the branch adds it (TOOL-aPunctualDriver-4), and read when
    `scan_reader_keys` finds a call passing it. A graded key with no reader that a row of `read_unscanned_readers` declares is disposed instead: one line naming its path and reason, printed
    after the summary, and no finding, where the path is a tracked file `derive_scanned_files` does
    not select; a declared key the scan reads, at an untracked path or at a scanned file is a finding
    (TOOL-dLandedOwners-3 S3), and so is each finding of the list's shape, graded or not. A graded,
    unread, undeclared key that `read_key_carriers` finds carried by at least one spec of its owner,
    every carrier's working-tree token `DEFERRED`, is disposed too, one line naming the carriers'
    paths, and any other carrier token, or no carrier, leaves the finding (TOOL-aDeferredReader-1). An
    added key whose owner has not landed is announced instead where `derive_live_readers` names a carrier,
    and its finding names the three ways out. Prints the summary line and the count of added keys, or why
    none was compared, on every run, and the announce line when it graded nothing. A Refusal reading the
    landed revision passes through, and so does a git read of this check that fails, by
    `read_git_or_refuse` (TOOL-dLandedOwners-4 S7)."""
    rows = policy.load_catalogue(kit)
    sha, _how = policy.derive_landed_revision(repo)
    owners = derive_landed_owners(repo, kit) if landed is None else set(landed)
    added, base, why = read_added_keys(repo, kit)
    new = {str(r["name"]) for r in added}
    graded = [r for r in rows if r.get("owner") in owners or str(r.get("name")) in new]
    spelled = scan_reader_keys(repo, kit) if graded else set()
    names = {str(r.get("name")) for r in rows}
    declared, findings = read_unscanned_readers(kit, names)
    paths = sorted({declared[str(r["name"])][1] for r in graded if str(r["name"]) in declared})
    scanned = set(derive_scanned_files(repo, kit)) if paths else set()
    tracked = set(read_git_or_refuse(repo, "--literal-pathspecs", "ls-files", "-z", "--", *paths).split("\0")
                  if paths else ())
    disposed = []
    carriers = {}  # owner -> {key: {path: token}}, read on the owner's first unread, undeclared key
    for r in graded:
        key, owner = str(r["name"]), r["owner"]
        unlanded = owner not in owners  # graded only because the branch adds it
        said = f"reader coverage: {key} (owner {owner}, " + (f"added since {base[:8]})" if unlanded else f"landed at {sha[:8]})")
        read = check_key_read(key, spelled, names)
        if key not in declared:
            if not read:
                if owner not in carriers:
                    carriers[owner] = read_key_carriers(repo, owner, kit)
                held = carriers[owner].get(key, {})
                if held and all(t == "DEFERRED" for t in held.values()):
                    disposed.append(f"reader coverage: {key} (owner {owner}) has no reader, and every spec "
                                    f"carrying it is DEFERRED: {', '.join(sorted(held))}")
                    continue
                live = derive_live_readers(repo, held, kit) if unlanded else []
                if live:
                    disposed.append(f"{said} has no reader yet, and a live unit carries it: {', '.join(live)}")
                else:
                    findings.append(f"{said} has no reader" + (": ship its reader in this unit, or leave the row out and "
                                                               "file an ask, or let a DEFERRED unit alone carry the key"
                                                               if unlanded else ""))
            continue
        _n, path, reason = declared[key]
        if read:
            findings.append(f"{said} is declared outside the scan, and the scan reads it: drop its row")
        elif path not in tracked:
            findings.append(f"{said} is declared read at {path}, which is not a tracked file")
        elif path in scanned:
            findings.append(f"{said} is declared read at {path}, which the scan reads: give the scan its shape instead")
        else:
            disposed.append(f"reader coverage: {key} (owner {owner}) declared outside the scan at {path}: {reason}")
    print(f"reader coverage: graded {len(graded)} of {len(rows)} catalogue key(s); "
          f"landed owners: {', '.join(sorted(owners)) or 'none'}")
    print(f"reader coverage: no added key was graded: {why}" if why else
          f"reader coverage: {len(added)} key(s) added since {base[:8]}")
    for line in disposed:
        print(line)
    if not graded:
        print(f"reader coverage: graded 0, so this arm checked nothing at {sha[:8]}")
    return len(graded), findings


def arm_reader_coverage(repo, kit):
    """`check_reader_coverage` over the repository: its population the catalogue's keys whose owner
    has landed or that the branch adds, so before any Owner build lands and with no key added it is 0,
    which this arm announces, never a finding
    (TOOL-dGroundRules-21 S5), and so is a landed revision that does not resolve, before any landing
    (TOOL-dGroundRules-25 S26). A Refusal, a landed build, a memory-tree kit or a git read of reader
    coverage that does not read, is the one finding."""
    rows, bad = load_rows(kit)
    if bad:
        return 0, "the catalogue did not parse", [bad]
    try:
        policy.derive_landed_revision(repo)
    except policy.Refusal as exc:  # announced: no landing yet is legal (TOOL-dGroundRules-25 S26)
        return None, f"no landed revision: {exc.why}", []
    try:
        n, findings = check_reader_coverage(repo, kit=kit)
    except policy.Refusal as exc:
        return len(rows), "no landed owners to grade", [(f"{exc.path}:{exc.line}", exc.why)]
    return (n, f"{n} of {len(rows)} catalogue key(s) graded for a reader" + ("" if n else ", no owner build landed"),
            [tuple(f.split(": ", 1)) for f in findings])


def arm_reader_join(repo, kit):
    """The catalogue's reader join (KICK-dKeptSession-19 S5): `policy.check_unnamed_list` over the
    design `policy.load_design` reads from `repo`, the one grade `policy.py lists --check` makes of
    the `unnamed-keys` ledger population (KICK-dKeptSession-69 S6). Where the repository's conf leaves
    every DESIGN_* key blank, as in every adopter, or `policy.check_legacy_graded` does not hold for
    the population, the list being gov's own and never installed, it grades nothing and says so. A
    memory-tree kit that does not resolve, or any other DesignRefusal, is the one finding where the
    population is graded, as `arm_reader_coverage` reds a memory-tree miss, and so is a Refusal of
    the census or the registration."""
    rows, bad = load_rows(kit)
    if bad:
        return 0, "the catalogue did not parse", [bad]
    design, miss = None, None
    try:
        design = policy.load_design(kit, repo)
    except LookupError as exc:
        miss = ("kit.toml", f"requires memory-tree, which does not resolve: {exc}")
    except ValueError as exc:
        if policy.check_design_blank(exc):
            return None, str(exc), []
        miss = (".memory-tree.conf", str(exc))
    try:
        if not policy.check_legacy_graded(repo, kit, policy.UNNAMED_POPULATION):
            return None, f"{policy.UNNAMED_LIST} · {policy.LEGACY_WITHHELD}", []
        if miss is not None:
            return len(rows), "the design was not read", [miss]
        findings, note = policy.check_unnamed_list(repo, kit, design)
    except policy.Refusal as exc:
        return 0, f"population {policy.UNNAMED_POPULATION} was not graded", [(f"{exc.path}:{exc.line}", exc.why)]
    m = sum(1 for r in rows if r.get("name"))
    n = m - len(policy.derive_unnamed_keys(rows, design))
    return m, f"{n} of {m} catalogue key(s) named on their owner's row · population {policy.UNNAMED_POPULATION} · {note}", findings


def arm_purposes(repo, kit):
    """The policy namespaces' purposes (KICK-dKeptSession-16 S5 to S7), graded as `memory.map-purpose`'s
    default, `review`, says: `policy.check_namespaces` over the catalogue's `[[namespace]]` rows, and
    `policy.check_unpurposed_list`, the one grade `policy.py lists --check` makes of the
    `unpurposed-namespaces` ledger population (KICK-dKeptSession-69 S6), so a namespace the list does
    not carry, or carries above its compare base, reds. The namespaces with no row that the list
    carries print as one `awaiting review` line and are no finding. Where `policy.check_legacy_graded`
    does not hold for the population, the list being gov's own and never installed, one `not graded`
    line prints and every unpurposed namespace prints as awaiting review with no finding; a Refusal of
    the census or the registration is a finding. The key is read through `policy.resolve` at the
    landed revision: any value but `review` is dTotalRecall's to arm and prints one line, graded as
    `review`; a read the reader refuses prints one NOTE line and takes the catalogue default. The
    population is the derived namespaces, and the arm prints its lines itself, as `arm_cap_census` does."""
    rows, bad = load_rows(kit)
    if bad:
        return 0, "the catalogue did not parse", [bad]
    purposed = policy.load_namespaces(kit)
    namespaces = policy.derive_policy_namespaces(rows)
    findings = policy.check_namespaces(purposed, namespaces)
    more, note = [], f"not graded · {policy.LEGACY_WITHHELD}"
    try:
        if policy.check_legacy_graded(repo, kit, policy.UNPURPOSED_POPULATION):
            more, note = policy.check_unpurposed_list(repo, kit)
        else:
            print(f"policy purposes: {policy.UNPURPOSED_LIST} · {note}")
    except policy.Refusal as exc:
        more, note = [(f"{exc.path}:{exc.line}", exc.why)], "not graded · refused"
    unpurposed = policy.derive_unpurposed(purposed, namespaces)
    red = {n for n, _why in more}
    awaiting = [n for n in unpurposed if n not in red]
    if awaiting:
        print(f"policy purposes: {len(awaiting)} awaiting review · {', '.join(awaiting)}")
    key = "memory.map-purpose"
    try:
        value = policy.resolve(key, repo).value
        if value != "review":
            print(f"policy purposes: {key} {value} is dTotalRecall's to arm; graded as review until it lands")
    except (policy.Refusal, UnicodeDecodeError) as exc:
        why = getattr(exc, "why", None) or str(exc)
        print(f"policy purposes: NOTE - {key} did not read ({why}); graded as review, its catalogue default")
    n = len(namespaces)
    return n, (f"{n} namespace(s), {n - len(unpurposed)} purposed, {len(awaiting)} awaiting review"
               f" · population {policy.UNPURPOSED_POPULATION} · {note}"), findings + more


# ---- the size caps (TOOL-dGroundRules-9) --------------------------------------------------------

# A request of the size switch as an enforcer spells it: a verb of budgets.py's CLI, a
# `resolve_caps` list, or the roles kit's `read_cap_answer`. `args` is the CLI's argument run, `list`
# the Python list's body and `one` the single request; a `$`-led or braced cap is DYNAMIC, named by
# the subject at run time.
REQUEST_SHAPES = re.compile(
    r"budgets\.py[\"']?[ \t]+(?P<verb>resolve|check)(?P<args>[^\n|;&)]*)"
    r"|resolve_caps\(\s*\[(?P<list>[^\]]*)\]"
    r"|read_cap_answer\(\s*(?P<one>[^,)]*)")
# An enforcer that asks the switch at all: a shape above, the policy kit's resolver anchor, or a
# call of budgets.py's own CLI entry from an embedded program.
ASKS_SHAPE = re.compile(r"budgets\.py|resolve_caps\(|read_cap_answer\(|budgets\.main\(")
LITERAL_SHAPE = re.compile(r"""[fFrRbB]{0,2}(["'])([^"'\n]*)\1""")
COMMENT_LEADS = ("#", "//")
JS_SUFFIXES = (".js", ".mjs", ".cjs")
# An escape, a quoted run, or a comment. A quote the statement never closes opens no run.
SHELL_TOKEN = re.compile(r"""\\[\s\S]|'[^']*'|"(?:\\[\s\S]|[^"\\])*"|(?<!\S)#.*""")
CONTINUED = re.compile(r"(?<!\\)(?:\\\\)*\\$")  # an odd number of trailing backslashes


def scan_cap_requests(text):
    """-> one entry per request REQUEST_SHAPES finds on a line that is not a comment: the cap a
    literal names, or None for a dynamic request. A request's cap is its text before `=`; a `check`
    run's last argument is the measure, never a cap."""
    out = []
    for line in text.splitlines():
        if line.lstrip().startswith(COMMENT_LEADS):
            continue
        for m in REQUEST_SHAPES.finditer(line):
            if m["verb"]:
                toks = [t.strip("\"'") for t in m["args"].split()]
                toks = [t for t in toks if t and not t.startswith("-") and ">" not in t]
                caps = toks[:-1] if m["verb"] == "check" else toks
            else:
                body = m["list"] if m["list"] is not None else m["one"]
                caps = [s for _q, s in LITERAL_SHAPE.findall(body)] or [None]
            out += [None if c is None or c.startswith("$") or "{" in c.split("=")[0] else c.split("=")[0]
                    for c in caps]
    return out


def derive_docstring_lines(text):
    """The 1-based lines inside a Python file's module, class and function docstrings, which read as
    comments; an empty set for text that does not parse."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return set()
    out = set()
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and body:
            first = body[0]
            if isinstance(first, ast.Expr) and isinstance(getattr(first, "value", None), ast.Constant) \
                    and isinstance(first.value.value, str):
                out.update(range(first.lineno, (first.end_lineno or first.lineno) + 1))
    return out


def derive_code_files(repo, kit, tests=False):
    """The tracked code files, CODE_PATHSPECS, outside this kit's directory, the memory root and
    `help/`, and not a self-test by READER_SKIPPED: the population both size-cap arms read. With
    `tests` the self-tests too, where most copies of this kit live (TOOL-dFullSatchel-2)."""
    skip = tuple(p for p in ((policy.run_git(kit, "rev-parse", "--show-prefix") or "").strip(),
                             read_memory_root(repo) + "/", "help/") if p)
    return [f for f in (policy.run_git(repo, "ls-files", "-z", "--", *CODE_PATHSPECS) or "").split("\0")
            if f and not f.startswith(skip) and (tests or not READER_SKIPPED.search(f))]


# A READ of a file, never a mention (TOOL-dGroundRules-21 S18): a call or command that opens it,
# followed on its line by the file's name.
READ_SHAPE = r"(?:readFileSync|\bopen\(|\bcat\b|git show)"


def arm_single_reader(repo, path, reader_dir, const=""):
    """Each tracked code file of `derive_code_files`, outside `reader_dir`, the directory holding the
    file's one reader, the memory root, `help/` and the self-tests, that READS the file `path` names:
    a line that is neither a comment nor inside a Python docstring and spells READ_SHAPE followed on
    the line by the file's name, or names `const`, the constant its one reader defines for that name.
    ONE scanner for every file with one reader (TOOL-dGroundRules-21 S20): the mirror's arm and the
    limits file's are two rows of it in ARMS, so a mention in a comment, a docstring or a test's data
    reds neither, and a direct read reds both alike."""
    name = posixpath.basename(path)
    rx = re.compile(READ_SHAPE + r".*" + re.escape(name) + (rf"|\b{re.escape(const)}\b" if const else ""))
    prefix = (policy.run_git(reader_dir, "rev-parse", "--show-prefix") or "").strip()
    files = derive_code_files(repo, reader_dir)
    out = []
    for f in files:
        text = policy.read_text_or_none(Path(repo, f))
        if text is None or (name not in text and not (const and const in text)):
            continue
        doc = derive_docstring_lines(text) if f.endswith(".py") else set()
        hits = [str(n) for n, ln in enumerate(text.splitlines(), 1)
                if n not in doc and not ln.lstrip().startswith(COMMENT_LEADS) and rx.search(ln)]
        if hits:
            out.append((f, f"reads {name} at line {', '.join(hits)}; its one reader is in {prefix or 'this kit'}, "
                           "so ask that reader rather than reading the file"))
    return len(files), f"{len(files)} tracked code file(s) outside {prefix or 'the kit'}, the memory root, help/ and the self-tests", out


# The table a kit holds the catalogue's defaults in, for an install with no policy kit to ask.
DEFAULTS_TABLE = "POLICY_DEFAULTS"


def read_adapter_defaults(text):
    """-> [(line, key, value)] of each row of a module-level `DEFAULTS_TABLE = {...}` of the Python `text`, a row's part spelled by a
    module constant read as the string that constant is given; a part that is neither is None, as both are for a table that is no
    dict written in place. A SyntaxError raises."""
    body = ast.parse(text).body
    names = {n.targets[0].id: n.value.value for n in body if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
             and isinstance(n.value, ast.Constant)}
    rows = []
    for node in body:
        if any(isinstance(t, ast.Name) and t.id == DEFAULTS_TABLE for t in getattr(node, "targets", [getattr(node, "target", None)])):
            pairs = list(zip(node.value.keys, node.value.values)) if isinstance(node.value, ast.Dict) else [(None, None)]
            rows += [(node.lineno, *(getattr(part, "value", None) if isinstance(part, ast.Constant) else names.get(getattr(part, "id", ""))
                                     for part in pair)) for pair in pairs]
    return rows


def arm_adapter_defaults(repo, kit):
    """Each row of a `DEFAULTS_TABLE` of the tracked Python files of `derive_code_files` whose value is not the `default` of its catalogue
    row, whose key no row names, or which `read_adapter_defaults` cannot read (DEPL-dShippedRelease-125 S27): a kit that says its key's
    default where no policy kit resolves would print a stale one. The population is the rows. WHAT IT DOES NOT CHECK: a default a kit
    holds under another name, or one it holds in shell or JavaScript."""
    rows, bad = load_rows(kit)
    if bad:
        return 0, "the catalogue did not parse", [bad]
    owed = {r.get("name"): str(r["default"]) for r in rows if "default" in r}
    n, tables, out = 0, 0, []
    for f in (f for f in derive_code_files(repo, kit) if f.endswith(".py")):
        text = policy.read_text_or_none(Path(repo, f))
        if text is None or DEFAULTS_TABLE not in text:
            continue
        try:
            held = read_adapter_defaults(text)
        except SyntaxError as exc:
            out.append((f, f"does not parse, so no row of its {DEFAULTS_TABLE} is read: {exc}"))
            continue
        n, tables = n + len(held), tables + bool(held)
        for line, key, value in held:
            if key is None or value is None:
                out.append((f"{f}:{line}", f"a row of {DEFAULTS_TABLE} is no literal and no constant of the module, so it is not read"))
            elif key not in owed:
                out.append((key, f"no catalogue row names this key with a default, and {f} holds one for it"))
            elif str(value) != owed[key]:
                out.append((key, f"its default reads {value!r} in {f} and {owed[key]!r} in the catalogue: write the catalogue's there"))
    return n, f"{n} row(s) of {tables} {DEFAULTS_TABLE} table(s) against the catalogue", out


def derive_reader_modules(reader):
    """The file names of the modules `reader` imports from its own directory, sorted: every import
    statement of the file, one inside a function included, whose `<name>.py` sits beside it."""
    reader = Path(reader)
    names = set()
    for node in ast.walk(ast.parse(reader.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module.split(".")[0])
    return sorted(f"{n}.py" for n in names if n != reader.stem and reader.with_name(f"{n}.py").is_file())


def scan_statements(path, text):
    """-> (first line, text) per statement of the file `path` names. A Python file's is one logical
    line, its comments left out, and one of string tokens alone, a docstring, is none. Any other
    file, and a Python file that does not tokenize, is read by line. A COMMENT_LEADS line where no
    statement is open is none, and a `#` that starts a line or follows whitespace, outside quotes, is
    a comment, which is no part of the statement. A quote opened on one line and closed on its
    continuation is one run, and one the statement never closes opens none. The next line belongs to the
    statement where, its comment stripped, it ends in an odd number of backslashes."""
    out, held = [], []
    if path.endswith(".py"):
        try:
            for tok in tokenize.generate_tokens(io.StringIO(text).readline):
                if tok.type in (tokenize.NEWLINE, tokenize.ENDMARKER):
                    if any(t.type != tokenize.STRING for t in held):
                        out.append((held[0].start[0], " ".join(t.string for t in held)))
                    held = []
                elif tok.type not in (tokenize.COMMENT, tokenize.NL, tokenize.INDENT, tokenize.DEDENT):
                    held.append(tok)
            return out
        except (tokenize.TokenError, SyntaxError):
            out = []
    held, first, lines = "", 0, text.splitlines()
    for n, line in enumerate(lines, 1):
        if not first and line.lstrip().startswith(COMMENT_LEADS):
            continue
        held, first = SHELL_TOKEN.sub(lambda m: "" if m[0].startswith("#") else m[0], held + line), first or n
        if CONTINUED.search(held) and n < len(lines):
            held += "\n"
            continue
        out.append((first, held))
        held, first = "", 0
    return out


def read_claimed_files(repo):
    """The paths an adopter's install receipt records as `engine`, the files gov's updates overwrite;
    none for gov's own source-mode receipt, for no receipt and for one that does not read, which
    `arm_cap_census` reds."""
    try:
        tree, held = policy.derive_census_tree(repo)
    except policy.Refusal:
        return set()
    rows = held.get("files") if tree == "adopter" else None
    return {r.get("path") for r in rows if isinstance(r, dict) and r.get("role") == "engine"} if isinstance(rows, list) else set()


def arm_kit_copies(repo, kit, reader=policy.__file__):
    """Each statement of the tracked code outside `kit`, self-tests included, that names the reader
    and at least one, not all, of the modules `derive_reader_modules` answers for it: a typed copy of
    this kit that leaves a module behind, whose reader refuses every committed policy file
    (TOOL-dFullSatchel-2). One finding per statement, keyed `<file>:<line>`. A reader importing fewer
    than two modules is the one finding and the population the reader itself, since no list can then name
    some and not all and `run_arm` adds a finding to a population of 0.

    A typed list names every module in one statement, so a whole copy over several statements is red by
    design, and a copy by pattern leaves the kit's `kit.toml` out. Two groups of files are left out: the
    JavaScript ones, by JS_SUFFIXES, and in an adopter those `read_claimed_files` answers, another
    installed kit's, which gov's own bar grades before they ship. The population counts the second.

    WHAT IT DOES NOT SEE: a list naming no module; a list split so that no statement names the reader and
    a module; a list of names without `.py`; a shell array over several lines; a JavaScript file; an
    adopter's own edit of a file the receipt claims; and the names after a ` #` whose quotes nest inside a
    command substitution. TWO TEXTS THAT ARE NO COPY AND RED: a message outside a comment, and a line
    inside a `/* */` block of a program held in a shell file."""
    name, modules = Path(reader).name, derive_reader_modules(reader)
    if len(modules) < 2:
        return 1, f"1 reader, {name}, its imports read and no tracked code graded", [
            (Path(reader).as_posix(), f"imports {len(modules)} module(s) beside it, and this arm needs two: a list naming one names all")]
    shapes = {n: re.compile(rf"(?<![\w.-]){re.escape(n)}(?![\w-])") for n in (name, *modules)}
    read, claimed = [f for f in derive_code_files(repo, kit, tests=True) if not f.endswith(JS_SUFFIXES)], read_claimed_files(repo)
    files = [f for f in read if f not in claimed]
    out = []
    for f in files:
        text = policy.read_text_or_none(Path(repo, f))
        if text is None or name not in text:
            continue
        for line, statement in scan_statements(f, text):
            held = [m for m in modules if shapes[m].search(statement)]
            if held and len(held) < len(modules) and shapes[name].search(statement):
                out.append((f"{f}:{line}", f"this statement names {name} and {' and '.join(held)} and not "
                            f"{' and '.join(m for m in modules if m not in held)}, which {name} imports too; copy the "
                            "kit's *.py and *.toml by pattern, its kit.toml left out, or name every module in one statement"))
    prefix = (policy.run_git(kit, "rev-parse", "--show-prefix") or "").strip()
    return len(files), (f"{len(files)} tracked code file(s), self-tests included, outside {prefix or 'the kit'}, "
                        f"the memory root and help/, JavaScript unread · {len(read) - len(files)} file(s) of an installed kit left out"), out


RECEIPT_REL, REGISTRY_REL = policy.RECEIPT_REL, policy.REGISTRY_REL  # the census tree is the core module's (TOOL-dGroundRules-76)


def arm_cap_census(repo, kit):
    """The cap census joined to the tree both ways (TOOL-dGroundRules-9).

    Census to tree, by the tree `derive_census_tree` answers (TOOL-dGroundRules-22): on the source
    tree each row's enforcer is a file at its `enforcer` path, `{prefix}` read as the directory holding
    the found `govkit/`, `ships` unread; on an `unadopted` tree, neither receipt nor registry, every
    row is announced as an adopter with no kit installed reads it (TOOL-dGroundRules-29); in an adopter a
    `ships = false` row is announced, `<name> · enforcer not shipped`, a row whose `kit` the receipt's
    `kits` lacks is announced, `<name> · kit <kit> not installed`, and every other row's enforcer is
    a file at its `installed` path, `{prefix}` read as the receipt's `prefix`. Each announce is one
    `cap census:` line. A graded `switch` row's enforcer asks the policy kit and names the cap on a
    line that is not a comment, a `limits:` row's naming it by the subject's key at run time; an
    outside row's enforcer makes no request naming it; and each row has its case in CAP_CASES. Tree
    to census: a request in a `derive_code_files` file naming a cap no row names, a CAP_CASES case for
    no row, and a row of the limits file in the tree, parsed by `budgets.parse_limits_rows`, no
    `limits:` row names. A census or a receipt that does not read, a source-mode receipt with no registry
    (TOOL-dSafePassage-103), or two registries, is the one finding."""
    try:
        census = budgets.read_cap_census(repo)
    except policy.Refusal as exc:
        return 0, "the cap census did not read", [(f"{exc.path}:{exc.line}", exc.why)]
    try:
        tree, held = policy.derive_census_tree(repo)  # the receipt in an adopter, the tool root on the source
    except policy.Refusal as exc:
        return 0, "the tree under test did not derive", [(exc.path, exc.why)]
    if tree == "invalid":  # TOOL-dGroundRules-32 S11: a receipt of the wrong shape is no adopter that installed nothing
        return 0, "the install receipt did not read", [(RECEIPT_REL, f"its {held} is not of the shape the deployer writes")]
    out, told = [], []
    for cap in census.values():
        if tree == "source":
            rel = budgets.resolve_prefix_token(cap.enforcer, held)
            missing = f"its enforcer {rel} is not a file in this tree"
        elif not cap.ships:
            told.append(f"{cap.name} · enforcer not shipped")
            rel = None
        elif tree == "unadopted" or cap.kit not in (held.get("kits") or []):
            told.append(f"{cap.name} · kit {cap.kit} not installed")
            rel = None
        else:
            rel = budgets.resolve_prefix_token(cap.installed, held.get("prefix"))
            missing = f"its enforcer is not a file at {rel}, where kit {cap.kit} installs it"
            # A KIT HOMED ELSEWHERE IS FOUND THROUGH THE RECEIPT (TOOL-dHomeGraded-1 S4). The prefix
            # path is the default home; an adopter that installs the memory-tree kit flat under its
            # prefix has the enforcer one directory up, and the receipt's `source` column is the only
            # record of where it went. `resolve_kit_dir` reads that column, as the readers above do.
            _home = cap.installed.split("/")
            if not Path(repo, rel).is_file() and len(_home) == 3 and _home[0] == "{prefix}":
                try:
                    found = resolve_kit_dir(_home[1], _home[2], repo) / _home[2]
                    rel = found.relative_to(Path(repo).absolute()).as_posix()
                except (LookupError, ValueError):
                    pass
        path = Path(repo, rel) if rel else None
        if path and not path.is_file():
            out.append((cap.name, missing))
        elif path:
            text = policy.read_text_or_none(path) or ""
            code = "\n".join(ln for ln in text.splitlines() if not ln.lstrip().startswith(COMMENT_LEADS))
            if cap.cls == "switch" and not ASKS_SHAPE.search(code):
                out.append((cap.name, f"its enforcer {rel} asks the policy kit nothing, so the switch never reaches it"))
            elif cap.cls == "switch" and not cap.home.startswith("limits:") \
                    and not re.search(rf"(?<![\w.-]){re.escape(cap.name)}(?![\w-])", code):
                out.append((cap.name, f"its enforcer {rel} never names it outside a comment"))
            elif cap.cls != "switch" and cap.name in scan_cap_requests(text):
                out.append((cap.name, f"is {cap.cls}, outside the switch, and its enforcer {rel} requests a mode for it"))
        if cap.name not in CAP_CASES:
            out.append((cap.name, f"has no budgets-cap-{cap.name} case in CAP_CASES"))
    out += [(name, "is a CAP_CASES case for no census row") for name in CAP_CASES if name not in census]
    files, asked = derive_code_files(repo, kit), 0
    for f in files:
        for cap in scan_cap_requests(policy.read_text_or_none(Path(repo, f)) or ""):
            asked += 1
            if cap is not None and cap not in census:
                out.append((cap, f"is requested by {f} and names no census row"))
    lrel = budgets.derive_limits_rel()
    lrows = budgets.parse_limits_rows(policy.read_text_or_none(Path(repo, lrel)))
    homes = {c.home.partition(":")[2] for c in census.values() if c.home.startswith("limits:")}
    out += [(k, f"is a row of {lrel} no limits: census row names, so nothing enforces it")
            for k in sorted(set(lrows) - homes)]
    for ln in told:
        print(f"cap census: {ln}")
    return len(census), (f"{len(census)} census row(s) joined to their enforcers and cases, {len(told)} announced "
                         f"· {asked} request(s) in {len(files)} tracked code file(s) · {len(lrows)} row(s) of {lrel}"), out


# ---- the named presets (KICK-dKeptSession-1) ----------------------------------------------------

LOOP_UNRESOLVED = "not graded · the loop kit does not resolve"


def read_selects(loop):
    """{(key, the value as compact JSON)} of the `[[selects]]` rows of `loop.toml` in the loop kit's
    directory `loop`; a Refusal naming the file where it does not read."""
    path = Path(loop) / "loop.toml"
    try:
        rows = tomllib.loads(path.read_text(encoding="utf-8")).get("selects") or []
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise policy.Refusal(path.as_posix(), 0, f"does not read: {exc}") from None
    return {(r["key"], policy.render_json(r["value"])) for r in rows if isinstance(r, dict) and "key" in r and "value" in r}


def check_preset_loads(store, kit, repo, loader):
    """-> (the two halves' note, findings) for each shipped preset of `store`: its load by `loader`,
    `presets.load_preset`'s signature, against the expansion rule run once on the `[[selects]]` pairs it
    assigns. The by-key half reds a refusal whose key and value no `[[selects]]` row names; the
    row-named half reds a row-named pair the rule refuses and the load admits, and names the pairs the
    rule admits, which it cannot grade until TOOL-dDeclaredLoop-101's judgement refuses one. Where the
    loop kit does not resolve from `kit`, both halves announce and nothing is a finding (§8 F7)."""
    try:
        loop = policy.resolve_kit_dir("loop", "guard.py", kit)
    except LookupError:
        return f"by-key half {LOOP_UNRESOLVED} · row-named half {LOOP_UNRESOLVED}", []
    try:
        named = read_selects(loop)
    except policy.Refusal as exc:
        return "the [[selects]] rows did not read", [(f"{exc.path}:{exc.line}", exc.why)]
    findings, loads, graded, admitted = [], 0, 0, set()
    for name in store.get("preset") or {}:
        try:
            load = loader(name, None, presets=store, here=kit, top=repo)
        except policy.Refusal as exc:
            findings.append((f"preset.{name}", f"the load did not answer: {exc.path}:{exc.line} · {exc.why}"))
            continue
        loads += 1
        refused = {(k, policy.render_json(v)) for k, v, _w in load.refusals}
        findings += [(f"preset.{name} · {k}", f"the load refuses {k} = {policy.render_toml_value(v)}, which no "
                      f"[[selects]] row names: {why}") for k, v, why in load.refusals if (k, policy.render_json(v)) not in named]
        pairs = [(policy.render_dotted(k), v) for k, v in load.assignment.items()
                 if (policy.render_dotted(k), policy.render_json(v)) in named]
        if not pairs:
            continue
        try:
            rule = {i for i, _w in presets.run_expansion_verb(loop / "guard.py", pairs, repo)[0]}
        except policy.Refusal as exc:
            findings.append((f"preset.{name}", f"the expansion rule did not answer: {exc.why}"))
            continue
        for i, (k, v) in enumerate(pairs):
            if i not in rule:
                admitted.add(policy.render_toml_value(v).strip('"'))
                continue
            graded += 1
            if (k, policy.render_json(v)) not in refused:
                findings.append((f"preset.{name} · {k}", f"the expansion rule refuses {k} = "
                                 f"{policy.render_toml_value(v)} and the load admits it"))
    note = f"by-key half {loads} load(s) · row-named half {graded} refused pair(s) graded"
    if admitted:
        note += f" · presets-core-only · not graded · TOOL-dDeclaredLoop-2 S8 admits {', '.join(sorted(admitted))}"
    return note, findings


def arm_presets(repo, kit, loader=presets.load_preset):
    """The shipped preset store beside `kit` (KICK-dKeptSession-1 S5): `presets.check_presets`' findings,
    then the two load halves of `check_preset_loads`, the loads run in `repo`. A store that does not
    read is the one finding; a store holding no preset is a population of 0, a finding."""
    rows, bad = load_rows(kit)
    if bad:
        return 0, "the catalogue did not parse", [bad]
    try:
        store = presets.load_presets(kit)
    except policy.Refusal as exc:
        return 0, f"{presets.STORE} did not read", [(f"{exc.path}:{exc.line}", exc.why)]
    findings = presets.check_presets(rows, store)
    shipped = store.get("preset") if isinstance(store.get("preset"), dict) else {}
    note, more = check_preset_loads(store, kit, repo, loader) if shipped else ("no load ran", [])
    n = len(presets.derive_presettable(rows, presets.derive_never(store), presets.derive_literal(store)))
    return len(shipped), f"{len(shipped)} preset(s), {n} presettable key(s) each · {note}", findings + more


# One row per arm: its name, its function (repo, kit) -> (population, why, findings), what a
# population of 0 means, `finding` or `announce` (TOOL-dGroundRules-21 S5), the choice the README's
# "Each arm in an adopter" table opens its last column with, and the reason for that choice. Every row
# declares both, and `arms-empty-declared` reds one that does not (TOOL-dGroundRules-25 S26): an
# undeclared `empty` reads a 0 as a finding, so it can only red, never pass silently.
Arm = namedtuple("Arm", "name run empty why", defaults=(None, None))
ARMS = [
    Arm("arm_schema", arm_schema, empty="announce",
        why="no policy file, or one setting no key, is legal before --scaffold"),
    Arm("arm_shape", arm_shape, empty="finding", why="the catalogue ships in the kit, so it always has rows"),
    Arm("arm_summaries", arm_summaries, empty="finding", why="the catalogue the list is graded against ships in the kit"),
    Arm("arm_direction", arm_direction, empty="finding", why="the catalogue's bound rows ship in the kit"),
    Arm("arm_on_invalid", arm_on_invalid, empty="finding",
        why="its population is HEAD, never 0; a HEAD that names no commit or holds no file is announced"),
    Arm("arm_mirror_parity", arm_mirror_parity, empty="finding",
        why="HEAD's mirror always holds keys; a HEAD naming no commit, or carrying neither file, is announced"),
    Arm("arm_mirror_landed", arm_mirror_landed, empty="announce",
        why="a landed revision that does not resolve, or sets no key, is legal before the first landing"),
    Arm("arm_mirror_readers", lambda repo, kit: arm_single_reader(repo, policy.MIRROR_REL, kit), empty="announce",
        why="a tree with no tracked code is legal"),
    Arm("arm_legacy_homes", arm_legacy_homes, empty="finding",
        why="gov's own list derives rows; with no list, or in an adopter's tree, it is announced"),
    Arm("arm_reader_coverage", arm_reader_coverage, empty="announce",
        why="no owner build landed, or no landed revision, is legal"),
    Arm("arm_reader_join", arm_reader_join, empty="announce",
        why="every DESIGN_* key blank, as in every adopter, or the list withheld from installs, is legal"),
    Arm("arm_limits_readers", lambda repo, kit: arm_single_reader(repo, budgets.LIMITS_NAME, kit, "LIMITS_NAME"),
        empty="announce", why="a tree with no tracked code is legal"),
    Arm("arm_kit_copies", arm_kit_copies, empty="announce", why="a tree with no tracked code is legal"),
    Arm("arm_adapter_defaults", arm_adapter_defaults, empty="announce", why="a tree where no kit holds a default of its own is legal"),
    Arm("arm_cap_census", arm_cap_census, empty="finding", why="the census ships in the kit, so it always has rows"),
    Arm("arm_presets", arm_presets, empty="finding", why="the presets ship in the kit, so the store always holds them"),
    Arm("arm_purposes", arm_purposes, empty="finding",
        why="the catalogue ships in the kit, so its dotted keys always derive a namespace"),
]
ARM = {a.name: a for a in ARMS}


def run_arm(arm, repo, kit):
    """-> (the verdict `main` prints after the arm's name, findings) for an Arm row:
    `<k> finding(s) · <population>`, or `not graded · <why>` where the arm answers None for its
    population, an announce that grades nothing (TOOL-dGroundRules-17), or answers 0 with no finding
    and declares `empty = "announce"` (TOOL-dGroundRules-21 S5); a 0 under `finding` is one more
    finding, so an arm that read nothing cannot read green."""
    n, population, findings = arm.run(repo, kit)
    if n is None or (n == 0 and arm.empty == "announce" and not findings):
        return f"not graded · {population}", findings
    if n == 0:
        findings = findings + [("population", f"zero, so this arm graded nothing: {population}")]
    return f"{len(findings)} finding(s) · {population}", findings


# ---- the fixture -------------------------------------------------------------------------------

def set_row_block(text, name, edit):
    """`text` with the [[key]] block whose name is `name` passed through `edit`."""
    blocks = text.split("[[key]]\n")
    for i, b in enumerate(blocks):
        if b.startswith(f"name = {policy.render_json(name)}\n"):
            blocks[i] = edit(b)
            return "[[key]]\n".join(blocks)
    raise ValueError(f"the catalogue has no row {name}")


def write_edit(path, edit):
    path.write_text(edit(path.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")


def derive_first_set_row(rows):
    return next(r["name"] for r in rows if isinstance(r.get("allowed"), dict) and r["allowed"].get("type") in policy.SET_TYPES)


def render_planted_row(summary):
    return (f'\n[[key]]\nname = "{PLANTED}"\nallowed = ["a"]\ndefault = "a"\n'
            + (f'summary = "{summary}"\n' if summary else "") + 'owner = "dGroundRules"\n')


def seed_empty_value(row):
    """The policy file sets this never-empty row's key to [], a placeholder segment filled as x."""
    segs = tuple("x" if s == "*" or (s.startswith("<") and s.endswith(">")) else s for s in row["name"].split("."))

    def seed(repo, kit, rows):
        Path(repo, *POLICY_FILE).write_text(f"{policy.render_dotted(segs)} = []\n", encoding="utf-8", newline="\n")
        return policy.render_dotted(segs), "never empty"
    return seed


def seed_no_empty(repo, kit, rows):
    name = derive_first_set_row(rows)
    write_edit(kit / policy.CATALOGUE, lambda t: set_row_block(
        t, name, lambda b: "".join(ln for ln in b.splitlines(keepends=True) if not ln.startswith("empty ="))))
    return name, "declares no `empty` rule"


def seed_unknown_field(repo, kit, rows):
    name = derive_first_set_row(rows)
    write_edit(kit / policy.CATALOGUE, lambda t: set_row_block(t, name, lambda b: b.replace("\n", '\nemtpy = "never"\n', 1)))
    return name, "unknown field `emtpy`"


def seed_usage_out_of_set(repo, kit, rows):
    write_edit(kit / policy.CATALOGUE, lambda t: set_row_block(
        t, "budgets.enforce", lambda b: re.sub(r"^usage = .*$", "usage = 'budgets.enforce = \"loud\"'", b, flags=re.M)))
    return "budgets.enforce", "its usage is refused"


def seed_summary_new_key(repo, kit, rows):
    write_edit(kit / policy.CATALOGUE, lambda t: t + render_planted_row(None))
    return PLANTED, "is not listed"


def seed_usage_new_key(repo, kit, rows):
    write_edit(kit / policy.CATALOGUE, lambda t: t + render_planted_row("A planted row with a summary and no usage."))
    return PLANTED, "is not listed"


def seed_list_grew(repo, kit, rows):
    write_edit(kit / policy.CATALOGUE, lambda t: t + render_planted_row(None))
    write_edit(kit / policy.LIST, lambda t: t + PLANTED + "\n")
    return PLANTED, "added to a shrink-only list"


def derive_first_bound(rows):
    return policy.derive_bounds(rows)[0]["name"]


def seed_direction_missing(repo, kit, rows):
    name = derive_first_bound(rows)
    write_edit(kit / policy.CATALOGUE, lambda t: set_row_block(
        t, name, lambda b: "".join(ln for ln in b.splitlines(keepends=True) if not ln.startswith("direction ="))))
    return name, "declares no direction"


def seed_direction_new_bound(repo, kit, rows):
    write_edit(kit / policy.CATALOGUE, lambda t: t + '\n[[key]]\nname = "zz.loop"\n'
               'allowed = { type = "retry-count", min = 1 }\ndefault = 3\nowner = "dGroundRules"\n')
    return "zz.loop", "declares no direction"


def seed_direction_wrong_value(repo, kit, rows):
    name = derive_first_bound(rows)
    write_edit(kit / policy.CATALOGUE, lambda t: set_row_block(
        t, name, lambda b: re.sub(r"^direction = .*$", 'direction = "raise-tightens"', b, flags=re.M)))
    return name, "must be raise-loosens"


def seed_namespace_new(repo, kit, rows):
    """`purposes-new` (KICK-dKeptSession-16 AC1): the planted key opens the namespace `zz`, which no
    `[[namespace]]` row purposes and the list at the compare base does not carry."""
    write_edit(kit / policy.CATALOGUE, lambda t: t + render_planted_row(None))
    return PLANTED.split(".", 1)[0], "declares no purpose"


# ---- the adopter's fresh target (TOOL-dGroundRules-16) ------------------------------------------

FRESH_TARGET = "adopter-fresh-target"
ADOPTER_SECTION = "Each arm in an adopter"


resolve_kit_dir = policy.resolve_kit_dir  # the kit's one inlined copy, in policy.py


def load_tree_lib(kit=KIT):
    """The memory-tree kit's `tree_lib`, its directory found by `resolve_kit_dir` from `kit`, this
    kit's own location unless a copy names its own (TOOL-dGroundRules-21 S25) -> the module;
    LookupError where no memory-tree kit is installed, ImportError where it does not import."""
    lib = str(resolve_kit_dir("memory-tree", "tree_lib.py", kit))
    if lib not in sys.path:
        sys.path.insert(0, lib)
    import tree_lib
    return tree_lib


def read_tree_modules(*stems):
    """{file name: bytes, CRLF folded} of every memory-tree module the modules `stems` reach by static
    imports, themselves included, as `import_walk.derive_module_closure` finds them, from the kit
    `resolve_kit_dir` finds: what a fixture copy holds, so a new import in that kit cannot red it
    (TOOL-dSteadyHold-9)."""
    lib = resolve_kit_dir("memory-tree", "import_walk.py", KIT)
    if str(lib) not in sys.path:
        sys.path.insert(0, str(lib))
    import import_walk
    paths = {p for s in stems for p in import_walk.derive_module_closure(str(lib / f"{s}.py"), [str(lib)])}
    return {Path(p).name: Path(p).read_bytes().replace(b"\r\n", b"\n") for p in sorted(paths)}


# The one bash rule, the `resolve_bash_py` block inlined from its canonical (TOOL-dGroundRules-25 S28,
# rewritten by TOOL-dWitnessedBar-26), and `resolve_bash`, this kit's `path or None` adapter over it.
# >>> resolve_bash_py -- canonical copy: resolve_bash.py in the gov lib dir (byte-identical; gated)
BASH_NAMES = ("bash.exe", "bash")


def wrong_shell_at(path, wsl):
    """True when `path` is a Windows checkout under WSL: `wsl` set and `path` under a single-letter
    `/mnt/<drive>/`, WSL's mount of a Windows drive (TOOL-dWitnessedBar-27). The twin of the shell
    block `refuse_wrong_shell`'s `wrong_shell_at` in `refuse-wrong-shell.sh` in the gov lib dir; a
    WSL path on its own disk, and any path where no WSL marker is set, is green."""
    p = str(path)
    return bool(wsl) and len(p) > 6 and p.startswith("/mnt/") and "a" <= p[5] <= "z" and p[6] == "/"


def scan_bash(script="", host=""):
    r"""`(found, tried, refusal)`: the bash to run, found by RUNNING each candidate, never by its name.

    GOV_BASH first, and when it is set nothing after it is tried; then Git's own `bin/bash.exe`, the
    third parent of `git --exec-path`; then each PATH directory's BASH_NAMES, a System32 or
    WindowsApps launcher reported and never run. A candidate passes when one run prints `uname -s` as
    its first line and exits 0, `test -f` on `script` included when one is given; on a `windows` host
    the answer must start MINGW or MSYS, so WSL's launcher, which answers `Linux` and drops `$1`, is
    refused under any name (gotcha subprocess-resolves-a-different-shell). Past GOV_BASH every
    candidate is run, `tried` holding one `<candidate>: <why>` for each and a repeat never twice;
    `found` is the first that passed, or "" with `refusal` naming every `tried` line, and the bare name
    `bash` is never returned. `host` is `windows` or `posix`, this host's when empty. No memo: an
    adapter keeps its own, so this stays a function a truth table can call twice. On a `posix` host
    the hosting file is judged first: WSL running it from a Windows checkout under `/mnt/` returns
    no `found`, an empty `tried` and the wrong-shell refusal, before any candidate is tried."""
    host = host or ("windows" if os.name == "nt" else "posix")
    if host == "posix":
        here = os.path.abspath(__file__)
        wsl = bool(os.environ.get("WSL_DISTRO_NAME")) or os.path.exists("/proc/sys/fs/binfmt_misc/WSLInterop")
        if wrong_shell_at(here, wsl):
            return "", [], ("WSL is running " + here + " from a Windows checkout under /mnt/; "
                            "run it with Git's bash (C:/Program Files/Git/bin/bash.exe)")
    tried, seen = [], set()

    def run_probe(cand):
        try:
            r = subprocess.run([cand, "-c", 'uname -s && { [ -z "$1" ] || test -f "$1"; }', "_", str(script)],
                               stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return "did not run"
        u = r.stdout.decode("utf-8", "replace").replace("\x00", "").split("\n")[0].strip()
        if not u:
            return "did not run"
        if host == "windows" and not u.startswith(("MINGW", "MSYS")):
            return "answered " + u
        return "runs" if r.returncode == 0 else "cannot see " + str(script)

    def check_candidate(cand):
        key = cand.lower() if host == "windows" else cand
        if key in seen:
            return False
        seen.add(key)
        low = cand.lower()
        why = "a launcher" if "/system32/" in low or "/windowsapps/" in low else run_probe(cand)
        tried.append(cand + ": " + why)
        return why == "runs"

    gov = os.environ.get("GOV_BASH", "")
    if gov:
        why = run_probe(gov)
        tried.append(gov + ": " + why)
        if why == "runs":
            return gov, tried, ""
        return "", tried, ("GOV_BASH is set to '" + gov + "' and " + why + ", so nothing after it is tried: "
                           "an override that is set and unusable is refused, never a fall-through")
    try:
        r = subprocess.run(["git", "--exec-path"], stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        ex = r.stdout.decode("utf-8", "replace").strip().replace("\\", "/") if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        ex = ""
    found = ""
    if not ex:
        tried.append("git --exec-path: did not run")
    else:
        cand = "/".join(ex.rstrip("/").split("/")[:-3]) + "/bin/bash.exe"
        if not os.path.isfile(cand):
            tried.append(cand + ": absent")
        elif check_candidate(cand):
            found = cand
    for d in os.environ.get("PATH", "").split(os.pathsep):
        for name in BASH_NAMES:
            cand = (d.rstrip("/\\") + "/" + name).replace("\\", "/")
            if d and os.path.isfile(cand) and check_candidate(cand):
                found = found or cand
    if found:
        return found, tried, ""
    return "", tried, ("no bash runs" + (" that can see " + str(script) if script else "") + ": "
                       + "; ".join(tried) + "; set GOV_BASH to Git's bash")
# <<< resolve_bash_py


def resolve_bash(script):
    """The bash that can SEE `script`, or None: the one `resolve_bash_py` block above, run with it,
    its refusal read as None (TOOL-dWitnessedBar-26)."""
    return scan_bash(script)[0] or None


def run_adopter_suite(name):
    """`adopter-suite` (TOOL-dGroundRules-21 S4): `adopt-policy.test.sh`, the adopter's sibling suite,
    which arms each of its refusal branches, run under the bash `resolve_bash` finds able to see it,
    so a leg executes the arms `check-arms.py` reads. The pass is its exit 0 AND its closing count line
    naming at least one arm passed and none failed (TOOL-dGroundRules-25 S29): a suite that is absent,
    that no bash can see, or that never reached its count is a WRONG, never a skip."""
    suite = KIT / "adopt-policy.test.sh"
    if not suite.is_file():
        return print_checks(name, [(name, f"{suite.name} beside the adopter", False, "absent, so no arm ran")])
    bash = resolve_bash(suite.as_posix())
    if bash is None:
        return print_checks(name, [(name, "a bash that can see the suite", False, "none: set GOV_BASH")])
    rc, out = run_case_argv(KIT, [bash, suite.as_posix()])
    count = re.search(r"^==== ([1-9][0-9]*) passed, 0 failed ====$", out, flags=re.M)
    return print_checks(name, [(name, f"bash {suite.name} exits 0 naming its arm count", rc == 0 and bool(count),
                                f"exit {rc} · {render_said(out, 'passed')}")])


def extract_arm_rows(text):
    """The README's "Each arm in an adopter" table -> {backticked first-column name: the leading word
    of its last column, `announce` or `finding` as written}, in order (TOOL-dGroundRules-25 S8)."""
    parts = text.replace("\r", "").split(f"\n## {ADOPTER_SECTION}\n", 1)
    section = parts[1].split("\n## ", 1)[0] if len(parts) == 2 else ""
    return {m[1]: m[2] for m in re.finditer(r"^\| `([^`]+)` \|.*\| ([A-Za-z-]*)[^|]*\|[ \t]*$", section, flags=re.M)}


def check_arm_lines(out, names):
    """-> one message per arm of `names` whose `--check` line in `out` is neither graded with no
    finding nor an announce, carrying its finding lines."""
    lines = out.replace("\r", "").split("\n")
    bad = []
    for arm in names:
        head = f"policy-check: {arm} · "
        at = next((i for i, ln in enumerate(lines) if ln.startswith(head)), None)
        if at is None:
            bad.append(f"{arm} printed neither its graded line nor an announce line")
            continue
        verdict = lines[at][len(head):]
        if verdict.startswith(("0 finding(s) · ", "not graded · ")):
            continue
        found = []
        for ln in lines[at + 1:]:
            if not ln.startswith("  "):
                break
            found.append(ln.strip())
        bad.append(f"{arm} {verdict.split(' · ')[0]}: " + "; ".join(found))
    return bad


SNAPSHOT_ROOTS = set()  # each root build_source_snapshot made, resolved: the roots run_govkit admits (TOOL-dGroundRules-34 S9)


def build_source_snapshot(source_root):
    """The root of a scratch clone whose HEAD commits `source_root`'s working tree over its HEAD
    (TOOL-dGroundRules-26). The deployer installs its own checkout's HEAD, never a working tree, so a
    case that installs through the clone's deployer grades the bytes under test, a file only the
    working tree holds included. `--shared` reads the source's objects through alternates, and with
    GIT_DIR set to the clone every new object lands in the clone's store, never the source's. `add -A`
    runs over a copy of the source's index with the source as work tree, and with the source's
    exclude file copied into the clone's (TOOL-dGroundRules-34 S1, S3), so the `.gitignore` files, that
    exclude file and the `core.excludesFile` the source reads, passed as `-c` (TOOL-dGroundRules-43
    S10), decide what counts, the rules `git status` in the
    source reads, and a file whose stat matches is not re-hashed. Every `--git-path` is absolute (S28),
    never resolved against the caller's working directory. A gitlink the source's index does not
    carry, a nested repository no ignore rule covers, is refused naming it and the exclude file (S4).
    Every git call runs with the memory-tree kit's GIT_ENV_LEAKS stripped, the copy the reader inlines
    (TOOL-dGroundRules-21 S9), so an ambient GIT_DIR or GIT_INDEX_FILE cannot retarget it. The root is
    added, resolved, to SNAPSHOT_ROOTS, the one set `run_govkit` admits (S9). The caller removes the
    root. -> Path; RuntimeError naming the failed step and git's first stderr line, the clone already
    removed."""
    base = {k: v for k, v in os.environ.items() if k not in policy.GIT_ENV_LEAKS}

    def run(step, *args, cwd=None, **env):
        p = subprocess.run(["git", "-c", "user.name=policy-fixture", "-c", "user.email=policy-fixture@invalid",
                            "-c", "commit.gpgsign=false", *args], cwd=cwd, env={**base, **env},
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if p.returncode:
            first = next((ln.strip() for ln in p.stderr.splitlines() if ln.strip()), "git printed nothing on stderr")
            raise RuntimeError(f"the snapshot's {step} step exited {p.returncode}: {first}")
        return p.stdout.strip()

    source = Path(source_root)
    s = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        run("clone", "clone", "--quiet", "--shared", "--no-checkout", source.as_posix(), s.as_posix())
        index = s / ".git" / "snapshot-index"
        held, ex = (Path(run(step, "-C", source.as_posix(), "rev-parse", "--path-format=absolute", "--git-path", rel))
                    for step, rel in (("index", "index"), ("exclude", "info/exclude")))
        if held.is_file():  # a source with no index yet starts the snapshot from an empty one
            shutil.copyfile(held, index)
        if ex.is_file():  # a linked worktree's resolves to the common directory's, which every checkout shares
            (s / ".git" / "info").mkdir(exist_ok=True)
            shutil.copyfile(ex, s / ".git" / "info" / "exclude")
        env = {"GIT_DIR": (s / ".git").as_posix(), "GIT_WORK_TREE": source.as_posix(), "GIT_INDEX_FILE": index.as_posix()}
        # TOOL-dGroundRules-43 S10: the source's effective core.excludesFile, every scope it sees, its
        # worktree configuration included; the clone's GIT_DIR alone would read the global one only
        xf = (policy.run_git(source, "config", "--type=path", "--get", "core.excludesFile") or "").strip()
        run("add", *(("-c", f"core.excludesFile={xf}") if xf else ()), "add", "-A", cwd=source, **env)
        tree = run("write-tree", "write-tree", **env)
        commit = run("commit-tree", "commit-tree", tree, "-p", "HEAD", "-m", "the working tree under test", **env)
        # TOOL-dQuietDisk-8 S3: sparse, leaving out memory/builds/ but each build's README.md, which the loop
        # gate reads for a DOD_CORE list row's build, and its red-fix records, which the red-fix join reads;
        # set after commit-tree, so the snapshot's tree is the working tree's, every path in it
        run("sparse", "-C", s.as_posix(), "sparse-checkout", "set", "--no-cone", "/*", "!/memory/builds/*/*",
            "/memory/builds/*/README.md", "/memory/builds/*/build/*-red-fix-*.md")
        run("checkout", "-C", s.as_posix(), "checkout", "--quiet", "--detach", commit)
        links = [{ln.split("\t", 1)[1] for ln in run(step, "-C", repo.as_posix(), *argv).splitlines()
                  if ln.startswith("160000 ")} for step, repo, argv in
                 (("ls-tree", s, ("ls-tree", "-r", "HEAD")), ("ls-files", source, ("ls-files", "-s")))]
        nested = sorted(links[0] - links[1])
        if nested:
            raise RuntimeError(f"the snapshot holds {', '.join(nested)} as a gitlink the source's index does not "
                               f"carry: a nested repository no ignore rule covers; ignore it in {ex.as_posix()}")
    except BaseException:
        remove_repo(s)
        raise
    SNAPSHOT_ROOTS.add(s.resolve())
    return s


def derive_requires_closure(ids):
    """-> (the registry ids `ids` and the closure of each entry's descriptor `requires`, in order; one
    message per id the deployer's registry does not resolve). Each id is read as a REGISTRY id, its
    descriptor the `descriptor` field of the registry under this kit's tool root, `{prefix}` resolved,
    never as a kit home: `agent-cap` is homed in `hooks` (TOOL-dGroundRules-25 S6)."""
    troot = budgets.derive_tool_root()
    top = Path((policy.run_git(KIT, "rev-parse", "--show-toplevel") or "").strip() or KIT.parent)
    reg = top / budgets.resolve_prefix_token("{prefix}/govkit/registry.toml", troot)
    try:
        entries = {str(e.get("id")): str(e.get("descriptor")) for e in
                   tomllib.loads(reg.read_text(encoding="utf-8")).get("entry", []) if isinstance(e, dict)}
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return list(ids), [f"the deployer's registry does not read: {type(exc).__name__}: {exc}"]
    out, todo, wrong = [], list(ids), []
    while todo:
        eid = todo.pop(0)
        if eid in out:
            continue
        out.append(eid)
        if eid not in entries:
            wrong.append(f"{eid} is selected or required and is no entry of {reg.relative_to(top).as_posix()}")
            continue
        try:
            desc = top / budgets.resolve_prefix_token(entries[eid], troot)
            todo += tomllib.loads(desc.read_text(encoding="utf-8")).get("requires", [])
        except (OSError, tomllib.TOMLDecodeError) as exc:
            wrong.append(f"the descriptor of {eid} does not read: {type(exc).__name__}: {exc}")
    return out, wrong


def resolve_govkit(root):
    """The deployer under `root` (TOOL-dGroundRules-34 S7, S8), located by `resolve_kit_dir`, home
    `govkit`, anchor `govkit.py`, from `<root>/<tool root>/policy`, the tool root this kit's own, as
    `budgets.derive_tool_root` resolves it (TOOL-dGroundRules-24 S4, TOOL-dGroundRules-43 S15).
    The one line of this file spelling the deployer's file name: every deployer run and the in-process
    load of `budgets-ships-join` take the path from here. -> Path; RuntimeError carrying the locator's
    LookupError text whole, the three places looked, so a missing deployer is one named WRONG wherever
    it is asked for."""
    try:  # TOOL-dGroundRules-43 S15: the kit's one locator, its refusal raised as the RuntimeError callers catch
        return resolve_kit_dir("govkit", "govkit.py", Path(root) / budgets.derive_tool_root() / KIT.name) / "govkit.py"
    except LookupError as exc:
        raise RuntimeError(str(exc)) from None


def read_deploy_answers(source_root):
    """`DEPLOY_FULL`'s `[answers]` in the deployer's own suite beside it under `source_root`
    (TOOL-dGroundRules-34 S23), read with `ast`, never imported: importing the suite runs its vintage
    pin and prints. The module's `DEPLOY_FULL` assignment, its constant string parts joined, a
    formatted part dropped, parsed with `tomllib`. -> {key: value}; RuntimeError naming the file where
    no such assignment is, or where the joined text does not parse into an `[answers]` table."""
    suite = resolve_govkit(source_root).with_name("selftest.py")
    try:
        tree = ast.parse(suite.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, ValueError) as exc:
        raise RuntimeError(f"{suite.as_posix()} does not parse: {exc}") from None
    value = next((n.value for n in tree.body if isinstance(n, ast.Assign)
                  and any(isinstance(t, ast.Name) and t.id == "DEPLOY_FULL" for t in n.targets)), None)
    parts = value.values if isinstance(value, ast.JoinedStr) else [value]
    text = "".join(p.value for p in parts if isinstance(p, ast.Constant) and isinstance(p.value, str))
    try:
        answers = tomllib.loads(text).get("answers") if value is not None else None
    except tomllib.TOMLDecodeError as exc:
        raise RuntimeError(f"DEPLOY_FULL in {suite.as_posix()} does not parse: {exc}") from None
    if not isinstance(answers, dict) or not answers:
        raise RuntimeError(f"no [answers] table of DEPLOY_FULL to install with in {suite.as_posix()}")
    return {str(k): str(v) for k, v in answers.items()}


def remove_gate_runner(desc):
    """Drop the `[gate_runner]` table `intake` seeds into the descriptor `desc` (TOOL-dGroundRules-34
    S22), its header comment and any `[gate_runner.*]` sub-table with it: a fixture target has no gate
    history, and with the table `apply` grades each leg it emits as new and reds. RuntimeError naming
    `desc` when the stripped text still parses to a `gate_runner` key or does not parse."""
    kept, skip = [], False
    for line in desc.read_text(encoding="utf-8").splitlines(keepends=True):
        if line.startswith(("# [gate_runner]", "[gate_runner")):
            skip = True
        elif skip and line.startswith("["):
            skip = False
        if not skip:
            kept.append(line)
    text = "".join(kept)
    try:
        left = "gate_runner" in tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        raise RuntimeError(f"{desc.as_posix()} does not parse once its [gate_runner] is stripped: {exc}") from None
    if left:
        raise RuntimeError(f"{desc.as_posix()} still declares a gate_runner after the strip")
    desc.write_text(text, encoding="utf-8", newline="")


def build_install_target(name, ids, answers=None):
    """A fresh target ready for the deployer (TOOL-dGroundRules-24, -26): `build_source_snapshot`'s
    clone of the tree under test, and beside it `git init` with a pinned autocrlf and a one-line README,
    over which the snapshot's deployer runs `intake` (TOOL-dGroundRules-34 S22): `ids` as `--kits`,
    this kit's tool root's name as the `prefix` answer, and one `--answer` per key of `answers`,
    `read_deploy_answers`'s where None, the one override the `intake-preset` case passes
    (KICK-dKeptSession-4 S4), so `intake` writes `.governance/deploy.toml`, the answers the closure needs
    and its `[gate_runner]` seed, and this builder types no descriptor and no answer list; the seed is
    then stripped (`remove_gate_runner`), and the target committed once, through `run_fixture_git`.
    Prints the snapshot line, with the snapshot's file count and the seconds it took (S27). -> (target, snapshot), which `run_govkit` installs from; the caller removes
    both directories. RuntimeError naming what is missing or which step failed, `intake`'s own refusal
    included, nothing left behind."""
    root = KIT.parent  # this kit's own resolved tool root; the target's prefix is its name, never spelled
    top = derive_source_top()
    if not top.parts:
        raise RuntimeError(f"no tree under test to snapshot: {KIT.as_posix()} is in no git repository")
    began = time.monotonic()
    try:
        s = build_source_snapshot(top)
    except (RuntimeError, OSError) as exc:
        raise RuntimeError(f"nothing was installed to grade: {exc}") from None
    took = time.monotonic() - began
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        answers = read_deploy_answers(top) if answers is None else answers
        snap, over = (policy.run_git(s, "rev-parse", "HEAD", "HEAD^") or "? ?").split()
        files = len((policy.run_git(s, "ls-tree", "-r", "HEAD") or "").splitlines())
        print(f"{name}: installing from snapshot {snap[:8]} of the working tree over HEAD {over[:8]} · "
              f"{files} files · {took:.1f}s")
        run_fixture_git(t, "init", "-q")
        run_fixture_git(t, "config", "core.autocrlf", "false")
        (t / "README.md").write_text("A fresh adopter of the policy kit.\n", encoding="utf-8", newline="\n")
        rc, out = run_govkit(s, top, "intake", "--target", t.as_posix(), "--kits", ",".join(ids),
                             "--answer", f"prefix={root.name}",
                             *(a for k, v in answers.items() for a in ("--answer", f"{k}={v}")))
        if rc:
            raise RuntimeError(f"the deployer's intake --kits {','.join(ids)} exited {rc}: {out.strip()}")
        remove_gate_runner(t / ".governance" / "deploy.toml")
        run_fixture_git(t, "add", "-A")
        run_fixture_git(t, "commit", "-q", "-m", "a fresh target")
    except BaseException:
        remove_repo(t)
        remove_repo(s)
        raise
    return t, s


def run_govkit(snapshot_root, source_root, *argv):
    """The one run of the deployer a case makes (TOOL-dGroundRules-27): `python <the deployer
    resolve_govkit finds under snapshot_root> <argv>`, with the remote probe off, GIT_ENV_LEAKS stripped
    and any commit taken, since the snapshot's is no release (DEPL-dShippedRelease-61 S2). The deployer installs its own checkout's HEAD, so any root `build_source_snapshot` did
    not make, `source_root` itself, a directory under it, a clone made by another route or the two
    arguments swapped, would grade some HEAD, never the bytes under test: a `snapshot_root` whose
    resolved path is not in SNAPSHOT_ROOTS is a RuntimeError naming it and `build_source_snapshot`,
    before any process starts (TOOL-dGroundRules-34 S9, S10). RuntimeError naming the path it looked at
    when the snapshot holds no deployer. -> (exit, output).

    Not the govkit kit's `run_in_gov` (its `matrix.py`), nor the `clone -q --local` checkout that
    harness runs it from (TOOL-dGroundRules-34 S33): this kit cannot import a sibling kit's test
    harness, `run_in_gov` has no source-root refusal, and its frozen clone grades HEAD, the exposure
    units 26 and 27 close for the policy cases."""
    if Path(snapshot_root).resolve() not in SNAPSHOT_ROOTS:
        raise RuntimeError(f"run_govkit: {Path(snapshot_root).as_posix()} is no root build_source_snapshot made "
                           f"of {Path(source_root).as_posix()}; take build_source_snapshot first")
    govkit = resolve_govkit(snapshot_root)  # the clone's deployer installs its HEAD
    env = {k: v for k, v in os.environ.items() if k not in policy.GIT_ENV_LEAKS}
    p = subprocess.run([sys.executable, str(govkit), *argv], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=dict(env, GOVKIT_NO_REMOTE_PROBE="1", GOVKIT_INSTALL_FROM="any-commit"))
    return p.returncode, (p.stdout + p.stderr).replace("\r", "")


def read_receipt_rows(t):
    """The install receipt's `files` rows of target `t`, each a dict."""
    return [r for r in json.loads(Path(t, RECEIPT_REL).read_text(encoding="utf-8")).get("files") or []
            if isinstance(r, dict)]


def derive_withheld_names(kit):
    """-> the file names `kit`'s `kit.toml` withholds from installs: each `include` of each `[[files]]`
    rule whose `role` is `project-owned`, in rule order, a string include read as a one-name list
    (TOOL-dLandedOwners-4 S3). A `kit.toml` that does not read raises as `open` and `tomllib` raise."""
    rules = tomllib.loads(Path(kit, "kit.toml").read_text(encoding="utf-8")).get("files", [])
    return [n for r in rules if r.get("role") == "project-owned"
            for n in (r.get("include") if isinstance(r.get("include"), list) else [r.get("include")])]


def check_installed_commit(receipt, head):
    """Why `receipt` was not installed from the snapshot whose HEAD is `head`, or "": its `gov_commit` is another
    commit, so the tree under test is not what installed the target (DEPL-dShippedRelease-25 S5)."""
    said = receipt.get("gov_commit")
    return "" if said == head else (f"the receipt's gov_commit is {said!r}, not the snapshot's HEAD {head}, so the tree "
                                    "under test is not what installed the target")


def run_fresh_target(name):
    """This kit installed by the deployer into a fresh target (TOOL-dGroundRules-24, -26): by
    `build_install_target`, then the deployer's `apply` through `run_govkit` with this kit's id and `run-gates`, and the closure
    of their `requires` read as registry ids (TOOL-dGroundRules-25 S6, S7). Every file under the
    target's tool root must be a receipt row's `path`, the deployer's `check` must print no `is in the
    receipt and not on disk` line (TOOL-dGroundRules-32 S18), the receipt's `gov_commit` must be the
    snapshot's HEAD (TOOL-dGroundRules-34 S29, DEPL-dShippedRelease-25 S5), and no withheld file, each name `derive_withheld_names`
    reads, may be installed (S5, TOOL-dLandedOwners-4 S3). Then the installed `adopt-policy.sh`, found through
    its receipt row: `--scaffold`, exit 0 printing `mirror deferred` and writing no mirror, the
    install being staged (TOOL-dGroundRules-31); `--check` with the install staged; the install
    committed; `--scaffold` again, which renders the mirror once its inputs are committed, and the
    installed `policy.py mirror --check`, exit 0; the mirror committed (S7); `--check` again; and the installed `regen.py --check`, exit 0, the adopter's bar's
    preflight. Each `--check` must exit 0 with every arm graded clean or announced (S26), print
    `arm_schema` grading the scaffold's keys with no finding, `arm_mirror_readers` grading at least one
    staged code file of the memory-tree kit with no finding, the reader-coverage arm `not graded`, and
    `arm_legacy_homes` `not graded · the list is gov's own` (S5); with an adopter-written list at the
    installed kit's directory, `--check` must still announce it and find nothing (S11). The README's
    table is joined to ARMS both ways, and each row's last column opens with its arm's `empty` (S8); and
    an Arm planted with a population of 0 must print one finding under `finding` and none, `not graded`,
    under `announce` (TOOL-dGroundRules-21 S5). A missing deployer, a refused `run_govkit` or a refused `apply` is a WRONG,
    and nothing after it runs. Prints its lines. -> (assertions, wrong)."""
    names = [a.name for a in ARMS]
    listed = extract_arm_rows((KIT / "README.md").read_text(encoding="utf-8"))
    wrong = [f"{n} is in ARMS with no row in README.md \"{ADOPTER_SECTION}\" (unlisted)" for n in names if n not in listed]
    wrong += [f"README.md \"{ADOPTER_SECTION}\" lists {n}, which ARMS lacks (stale)" for n in listed if n not in names]
    wrong += [f"{a.name} declares empty = {a.empty!r} and its README.md \"{ADOPTER_SECTION}\" row opens its last "
              f"column with {listed[a.name]!r}" for a in ARMS if a.name in listed and listed[a.name] != a.empty]
    asserted = 2 * len(set(names) | set(listed)) + 2
    for empty, want in (("finding", "1 finding(s) · "), ("announce", "not graded · ")):
        verdict, _f = run_arm(Arm("planted", lambda _r, _k: (0, "a planted empty population", []), empty), None, KIT)
        asserted += 1
        if not verdict.startswith(want):
            wrong.append(f"an Arm planted with population 0 under `{empty}` printed {verdict!r}, not {want!r}")
    # KICK-dKeptSession-4 S4: the installed file carries the `preset` key the install answered, so the
    # count is the scaffold's under that answer; a failed read is the install's own WRONG below.
    try:
        preset = read_deploy_answers(derive_source_top()).get("preset")
    except RuntimeError:
        preset = None
    keys = sum(1 for _ in policy.scan_keys(tomllib.loads(policy.render_scaffold(policy.load_catalogue(KIT),
                                                                                 preset=preset)), []))
    lines = {"arm_schema": re.compile(rf"0 finding\(s\) · {keys} key\(s\) of "),
             "arm_mirror_readers": re.compile(r"0 finding\(s\) · [1-9][0-9]* tracked code file\(s\)"),
             "arm_reader_coverage": re.compile(r"not graded · "),
             "arm_legacy_homes": re.compile(r"not graded · the list is gov's own")}
    desc = tomllib.loads((KIT / "kit.toml").read_text(encoding="utf-8"))
    withheld = derive_withheld_names(KIT)
    ids, missed = derive_requires_closure([desc["id"], "run-gates"])
    wrong += missed
    root, rows, t, s = KIT.parent, None, None, None
    try:
        try:  # a refused run_govkit is this case's WRONG, as a failed snapshot is (TOOL-dGroundRules-27)
            t, s = build_install_target(name, ids)
            rc, out = run_govkit(s, derive_source_top(), "apply", "--target", t.as_posix(), "--kits", ",".join(ids))
            if rc:
                wrong.append(f"the deployer's apply --kits {','.join(ids)} exited {rc}, so nothing was installed to "
                             f"grade: {out.strip()}")
            else:
                rows = read_receipt_rows(t)
                # TOOL-dGroundRules-34 S29: what installed the target is the snapshot, by its commit, which no
                # other checkout holds. The snapshot's parent, planted in its place, must be named.
                head, over = (policy.run_git(s, "rev-parse", "HEAD", "HEAD^") or "? ?").split()
                said = json.loads(Path(t, RECEIPT_REL).read_text(encoding="utf-8"))
                asserted += 2
                why = check_installed_commit(said, head)
                if why:
                    wrong.append(why)
                if over not in check_installed_commit({**said, "gov_commit": over}, head):
                    wrong.append(f"a receipt planted at {over} reads as installed from the snapshot's HEAD {head}")
        except (RuntimeError, OSError, subprocess.CalledProcessError) as exc:
            wrong.append(str(exc))
        if rows is not None:
            paths = {r.get("path") for r in rows}
            held = sorted(f.relative_to(t).as_posix() for f in (t / root.name).rglob("*") if f.is_file())
            stray = [f"{f} is under the tool root and is no receipt row's path (stray)" for f in held if f not in paths]
            # TOOL-dGroundRules-32 S18: a receipt row missing from disk is the deployer's own check's to say.
            _rc, said = run_govkit(s, derive_source_top(), "check", "--target", t.as_posix())
            stray += [ln.strip() for ln in said.split("\n") if "is in the receipt and not on disk" in ln]
            stray += [f"{f} is installed, and kit.toml withholds it from every install (S5)"
                      for f in held if posixpath.basename(f) in withheld]
            asserted += len(held) + 2
            wrong += stray
            if not stray:
                print(f"policy-fixture: {name} · apply --kits {','.join(ids)} exited 0 into its target · the "
                      f"{len(held)} file(s) under {root.name}/ are each a receipt row's path, and govkit check "
                      f"finds every receipt row on disk · no withheld file installed: {', '.join(withheld)}")
            adopter = next((r["path"] for r in rows if r.get("kit") == desc["id"]
                            and str(r.get("path")).endswith("/adopt-policy.sh")), None)
            regen = next((r["path"] for r in rows if r.get("kit") == "run-gates"
                          and str(r.get("path")).endswith("/regen.py")), None)
            bash = resolve_bash((t / adopter).as_posix()) if adopter else None
            if adopter is None:
                wrong.append(f"the receipt has no row of kit {desc['id']} whose path ends in adopt-policy.sh")
            elif bash is None:
                wrong.append("no bash on PATH shares this filesystem: each was a System32 or WindowsApps launcher, "
                             "or none ran; set GOV_BASH")
            else:
                def run_adopter(mode):
                    p = subprocess.run([bash, (t / adopter).as_posix(), mode, "--target", t.as_posix()],
                                       capture_output=True, text=True, encoding="utf-8", errors="replace")
                    return p.returncode, p.stdout + p.stderr

                def grade_check(phase):
                    nonlocal asserted
                    rc, out = run_adopter("--check")
                    bad = check_arm_lines(out, names)
                    asserted += len(names) + 1 + len(lines)
                    wrong.extend(f"{phase}: {b}" for b in bad)
                    for arm, rx in lines.items():
                        said = next((ln for ln in out.replace("\r", "").split("\n")
                                     if ln.startswith(f"policy-check: {arm} · ")), "(no line)")
                        if not rx.search(said):
                            wrong.append(f"{phase}: {arm} printed {said!r}, not /{rx.pattern}/")
                    if rc:
                        wrong.append(f"{phase}: --check exited {rc}" + ("" if bad else f": {out.strip()}"))
                rc, out = run_adopter("--scaffold")  # TOOL-dGroundRules-31: the install is staged, so the mirror defers
                asserted += 1
                deferred, mirrored = "mirror deferred" in out, Path(t, *MIRROR_FILE).is_file()
                if rc or not deferred or mirrored:
                    wrong.append(f"the install-day --scaffold exited {rc}, printed {'' if deferred else 'no '}`mirror "
                                 f"deferred` and left {'a' if mirrored else 'no'} {policy.MIRROR_REL}: {out.strip()}")
                # TOOL-dGroundRules-41 S1: the help page's `## Install` section restates the printed deferral
                # line; one of its lines must hold the line's halves either side of the input name, in order.
                printed = next((ln.strip() for ln in out.replace("\r", "").split("\n")
                                if ln.strip().startswith("adopt-policy: mirror deferred")), None)
                if printed is not None:
                    asserted += 1
                    head, _sep, rest = printed.partition(" · ")
                    head += _sep
                    tail = rest[len(rest.split(" ", 1)[0]):]  # ponytail: an input name holds no space
                    try:
                        page = (derive_source_top() / "help" / "policy.md").read_text(encoding="utf-8")
                    except OSError:
                        page = None
                    plines = (page or "").replace("\r", "").split("\n")
                    at = next((i for i, ln in enumerate(plines) if ln.startswith("## Install")), None)
                    section = []  # (1-based page line number, line)
                    for i, ln in enumerate(plines[at + 1:] if at is not None else [], (at or 0) + 2):
                        if ln.startswith("## "):
                            break
                        section.append((i, ln))
                    # TOOL-dGroundRules-50 S1: the parity's own find yields the line it found, so the section is read once.
                    found = next((i for i, ln in section if head in ln and tail in ln[ln.index(head) + len(head):]), None)
                    if page is None or at is None or found is None:
                        why = ("is unreadable, so nothing restates" if page is None else "has no `## Install` section" if at is None
                               else "has no line under `## Install` holding")
                        wrong.append(f"help/policy.md {why} the deferral line the install-day --scaffold "
                                     f"printed: {printed}")
                    else:
                        print(f"policy-fixture: {name} · help/policy.md:{found} carries the deferral line")
                grade_check("with the install staged")
                run_fixture_git(t, "add", "-A")
                run_fixture_git(t, "commit", "-q", "-m", "install the policy kit")
                # ponytail: the memory-tree kit, which `requires` brings in, seeds its conf and stops on its
                # first run, and an adopter re-runs it to finish; the bar's preflight grades that tree. A
                # second kit that seeds and stops would be a second line here, or a loop over the receipt.
                mt = next((r["path"] for r in rows if str(r.get("path")).endswith("/adopt-memory-tree.sh")), None)
                if mt:
                    rc, out = run_case_argv(t, ["bash", mt, "--scaffold"])
                    if rc:
                        wrong.append(f"the memory-tree adopter's re-run exited {rc}: {render_said(out, 'memory-tree')}")
                rc, out = run_adopter("--scaffold")  # S7: the mirror renders once its inputs are committed
                asserted += 1
                if rc or not Path(t, *MIRROR_FILE).is_file():
                    wrong.append(f"--scaffold after the first commit exited {rc} and wrote "
                                 f"{'a' if Path(t, *MIRROR_FILE).is_file() else 'no'} {policy.MIRROR_REL}: {out.strip()}")
                else:
                    asserted += 1
                    rc, out = run_case_argv(t, [sys.executable, (t / adopter).with_name("policy.py").as_posix(),
                                                "mirror", "--check"])
                    if rc:
                        wrong.append(f"the installed policy.py mirror --check after the re-run exited {rc}: {out.strip()}")
                run_fixture_git(t, "add", "-A")
                run_fixture_git(t, "commit", "-q", "--allow-empty", "-m", "the mirror")
                grade_check("once the install and its mirror are committed")
                asserted += 1
                if regen is None:
                    wrong.append("the receipt has no row of kit run-gates whose path ends in regen.py")
                else:
                    rc, out = run_case_argv(t, [sys.executable, (t / regen).as_posix(), "--check"])
                    if rc:
                        wrong.append(f"the installed {regen} --check exited {rc}, so the bar's preflight refuses: "
                                     f"{render_said(out, 'STALE')}")
                # S11: an adopter-authored list at the installed kit's directory is never graded.
                (t / adopter).with_name(policy.LEGACY_LIST).write_text("# an adopter's own list\nzz.home\tzz\n",
                                                                       encoding="utf-8", newline="\n")
                grade_check(f"with an adopter-written {policy.LEGACY_LIST} beside the installed kit")
    finally:
        for d in (t, s):
            if d is not None:
                remove_repo(d)
    for w in wrong:
        print(f"policy-fixture: {name} · WRONG: {w}")
    if not wrong:
        print(f"policy-fixture: {name} · every arm graded clean or announced, with the install staged, once it "
              f"and its mirror are committed, and beside an adopter's list · the installed regen.py --check "
              f"exits 0 · the README table names exactly the {len(names)} arm(s) of ARMS, each with its empty")
    return asserted, len(wrong)


PLAN_LINE = re.compile(r"^\s*(\S+)\s+\[([^\]]*)\]\s+(\S+)")  # a `plan` row: its mark, role and destination


def run_legacy_withheld_install(name):
    """`legacy-homes-withheld-install` (TOOL-dGroundRules-25 S9, re-pointed by TOOL-dWitnessedBar-20 S8):
    the target `build_install_target` makes for this kit and its `requires` closure, the deployer's
    `plan` over it through `run_govkit`, then `apply`. For every withheld file, each name the
    `project-owned` rules of this kit's `kit.toml` include (`derive_withheld_names`, TOOL-dLandedOwners-4
    S3), the plan must hold exactly one row ending `/<name>`, an `ORDER [project-owned]` row, and the
    applied target no file of that name; the plan must also hold no row naming the legacy-home list,
    which lives outside every kit at its ledger home. The receipt must hold this kit and `apply` exit 0,
    each checked once. A refused `apply` is a WRONG carrying its output (TOOL-dGroundRules-32 S16), and a
    `kit.toml` withholding nothing is one WRONG, since the case would check nothing."""
    ids, missed = derive_requires_closure([tomllib.loads((KIT / "kit.toml").read_text(encoding="utf-8"))["id"]])
    withheld = derive_withheld_names(KIT)
    checks = [("the selection", "every id resolves in the registry", False, m) for m in missed]
    if not withheld:
        checks.append(("the descriptor", "kit.toml's project-owned includes", False,
                       "kit.toml withholds nothing, so this case checks nothing"))
        return print_checks(name, checks)
    t = s = None
    try:
        t, s = build_install_target(name, ids)
        args = ("--target", t.as_posix(), "--kits", ",".join(ids))
        rc, out = run_govkit(s, derive_source_top(), "plan", *args)
        for withheld_name in withheld:
            rows = [m.groups() for m in map(PLAN_LINE.match, out.split("\n")) if m and m[3].endswith("/" + withheld_name)]
            said = "; ".join(f"{k} [{r.strip()}] {d}" for k, r, d in rows) or "no row"
            checks.append(("plan", f"exit 0, one ORDER [project-owned] row for {withheld_name} and no write or SIDE row",
                           rc == 0 and [(k, r.strip()) for k, r, _d in rows] == [("ORDER", "project-owned")],
                           f"exit {rc} · {said}"))
        planned = [m.groups() for m in map(PLAN_LINE.match, out.split("\n")) if m]
        rows = [g for g in planned if g[2].endswith("/" + policy.LEGACY_LIST)]
        said = "; ".join(f"{k} [{r.strip()}] {d}" for k, r, d in rows) or "no row naming it"
        checks.append(("plan", f"exit 0 with rows, none naming {policy.LEGACY_LIST}",
                       rc == 0 and bool(planned) and not rows, f"exit {rc} · {len(planned)} row(s) · {said}"))
        rc, out = run_govkit(s, derive_source_top(), "apply", *args)
        # The install is read from its receipt, never from apply's exit alone: an adopter step that
        # refuses after the files land still leaves them, and an empty target would hold no list.
        installed = Path(t, RECEIPT_REL).is_file() and any(r.get("kit") == ids[0] for r in read_receipt_rows(t))
        checks.append(("apply", f"the receipt holds kit {ids[0]}'s rows", installed,
                       f"apply exit {rc} · receipt {'holds' if installed else 'LACKS'} {ids[0]}"))
        for withheld_name in withheld:
            held = sorted(f.relative_to(t).as_posix() for f in t.rglob(withheld_name))
            checks.append(("apply", f"the target holds no {withheld_name}", not held, f"{held or 'none held'}"))
        checks.append(("apply", "exit 0 with DEPLOY_FULL's answers", rc == 0, f"exit {rc} · {out.strip().replace(chr(10), ' · ') if rc else 'ok'}"))
    except (RuntimeError, OSError, subprocess.CalledProcessError) as exc:
        checks.append((name, "the target", False, f"{type(exc).__name__}: {exc}"))
    finally:
        for d in (t, s):
            if d is not None:
                remove_repo(d)
    return print_checks(name, checks)


def run_intake_preset(name):
    """`intake-preset` (KICK-dKeptSession-4 AC1, AC2, AC3): this kit and its `requires` closure, with
    every `read_deploy_answers` answer but `preset`, must make `build_install_target` raise intake's
    exit 2 naming the missing `preset` and `Refusing to invent one`. With `preset = "strict"` added, the
    target's `.governance/deploy.toml` must carry it under `[answers]`, its `[policy]` table only the
    deployer's two switches; then `apply` through `run_govkit`, the install committed, the line after
    the policy file's header must be `preset = "strict"`, and the installed `policy.py get hooks.bypass
    --rev HEAD --explain` must print `refused` on stdout and the strict preset as its source on stderr."""
    ids, missed = derive_requires_closure([tomllib.loads((KIT / "kit.toml").read_text(encoding="utf-8"))["id"]])
    checks = [("the selection", "every id resolves in the registry", False, m) for m in missed]
    t = s = None
    try:
        answers = {k: v for k, v in read_deploy_answers(derive_source_top()).items() if k != "preset"}
        try:
            made = build_install_target(name, ids, answers=answers)
            for d in made:
                remove_repo(d)
            checks.append(("no preset answer", "intake refuses, exit 2", False, "intake exited 0 and the target was built"))
        except RuntimeError as exc:
            said = str(exc)
            checks.append(("no preset answer", "intake refuses, exit 2, naming the missing preset",
                           "exited 2" in said and "the selected kits need answer(s) preset" in said
                           and "Refusing to invent one" in said, said.replace("\n", " · ")))
        t, s = build_install_target(name, ids, answers=dict(answers, preset="strict"))
        deploy = tomllib.loads(Path(t, ".governance", "deploy.toml").read_text(encoding="utf-8"))
        switches = sorted((deploy.get("policy") or {}).keys())
        checks.append(("preset strict", "deploy.toml's [answers] carries preset = \"strict\", its [policy] only the two switches",
                       (deploy.get("answers") or {}).get("preset") == "strict"
                       and switches == ["on_baseline_red", "on_hook_block"],
                       f"answers.preset {(deploy.get('answers') or {}).get('preset')!r} · [policy] {switches}"))
        rc, out = run_govkit(s, derive_source_top(), "apply", "--target", t.as_posix(), "--kits", ",".join(ids))
        checks.append(("preset strict", f"apply --kits {','.join(ids)} exits 0", rc == 0,
                       f"exit {rc}" + (f" · {out.strip()}" if rc else "")))
        if rc == 0:
            run_fixture_git(t, "add", "-A")
            run_fixture_git(t, "commit", "-q", "-m", "install the policy kit")
            lines = Path(t, *POLICY_FILE).read_text(encoding="utf-8").split("\n")
            first = lines[policy.SCAFFOLD_HEADER.count("\n")] if len(lines) > policy.SCAFFOLD_HEADER.count("\n") else None
            checks.append(("preset strict", "the line after the policy file's header is preset = \"strict\"",
                           first == 'preset = "strict"', repr(first)))
            installed = next((r["path"] for r in read_receipt_rows(t) if r.get("kit") == ids[0]
                              and str(r.get("path")).endswith("/policy.py")), None)
            if installed is None:
                checks.append(("preset strict", "the receipt has the installed policy.py", False, "no such row"))
            else:
                env = {k: v for k, v in os.environ.items() if k not in policy.GIT_ENV_LEAKS}
                p = subprocess.run([sys.executable, (t / installed).as_posix(), "get", "hooks.bypass", "--rev", "HEAD",
                                    "--explain"], cwd=t, capture_output=True, text=True, encoding="utf-8",
                                   errors="replace", env=env)
                checks.append(("preset strict", "get hooks.bypass --rev HEAD --explain reads refused from the preset",
                               p.stdout.strip() == "refused" and "policy: hooks.bypass · preset · preset strict at " in p.stderr,
                               f"exit {p.returncode} · stdout {p.stdout.strip()!r} · stderr {p.stderr.strip()!r}"))
    except (RuntimeError, OSError, subprocess.CalledProcessError) as exc:
        checks.append((name, "the target", False, f"{type(exc).__name__}: {exc}"))
    finally:
        for d in (t, s):
            if d is not None:
                remove_repo(d)
    return print_checks(name, checks)


def run_census_default_adopter(name):
    """`census-default-adopter` (TOOL-dGroundRules-25 S12): this kit, its `requires` closure and
    `kickoff-manifest` installed by `apply` into the target `build_install_target` makes, with the
    answers that entry asks for, `DEPLOY_FULL`'s (TOOL-dGroundRules-32 S16), and without
    `check-line-length`; a refused `apply` carries its output. `arm_cap_census` over it must
    announce `line-length · kit check-line-length not installed`, grade the `manifest-bytes` row at the
    receipt's destination of `manifest-check.sh`, so no announce names it, and find nothing."""
    ids, missed = derive_requires_closure([tomllib.loads((KIT / "kit.toml").read_text(encoding="utf-8"))["id"],
                                           "kickoff-manifest"])
    checks = [("the selection", "every id resolves in the registry", False, m) for m in missed]
    t = s = None
    try:
        t, s = build_install_target(name, ids)
        rc, out = run_govkit(s, derive_source_top(), "apply", "--target", t.as_posix(), "--kits", ",".join(ids))
        installed = Path(t, RECEIPT_REL).is_file()
        checks.append(("apply", f"--kits {','.join(ids)} wrote its receipt", installed, f"apply exit {rc} · receipt "
                       + ("written" if installed else "ABSENT")))
        checks.append(("apply", "exit 0 with DEPLOY_FULL's answers", rc == 0, f"exit {rc} · {out.strip().replace(chr(10), ' · ') if rc else 'ok'}"))
        if installed:
            dest = next((r["path"] for r in read_receipt_rows(t) if str(r.get("path")).endswith("/manifest-check.sh")), None)
            with contextlib.redirect_stdout(io.StringIO()) as said:
                _n, _pop, found = arm_cap_census(t, KIT)
            want = "cap census: line-length · kit check-line-length not installed"
            checks.append(("the census", f"{want!r}, manifest-bytes graded at {dest}, and no finding",
                           bool(dest) and want in said.getvalue().splitlines()
                           and "cap census: manifest-bytes ·" not in said.getvalue() and not found,
                           f"{render_said(said.getvalue(), 'line-length ·')} · {found or 'no finding'}"))
            # TOOL-dHomeGraded-1 S4: an enforcer an adopter homes flat, one directory above its kit's
            # default home, is found through the receipt row that records where it went; with that row
            # gone too, the census names the default path it looked at.
            prefix = json.loads(Path(t, RECEIPT_REL).read_text(encoding="utf-8")).get("prefix")
            census = budgets.read_cap_census(t)
            cap = next((c for c in census.values() if c.ships and c.installed.count("/") == 2
                        and Path(t, budgets.resolve_prefix_token(c.installed, prefix)).is_file()), None)
            checks.append(("the flat-home plant", "an installed census enforcer under a kit home", cap is not None,
                           cap.name if cap else "none"))
            if cap is not None:
                home_rel = budgets.resolve_prefix_token(cap.installed, prefix)
                flat_rel = posixpath.join(posixpath.dirname(posixpath.dirname(home_rel)), posixpath.basename(home_rel))
                Path(t, home_rel).rename(Path(t, flat_rel))
                rec = json.loads(Path(t, RECEIPT_REL).read_text(encoding="utf-8"))
                for row in rec.get("files") or []:
                    if row.get("path") == home_rel:
                        row["path"] = flat_rel
                Path(t, RECEIPT_REL).write_text(json.dumps(rec), encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()):
                    _n, _pop, found = arm_cap_census(t, KIT)
                checks.append(("a flat-homed enforcer", f"{cap.name} found at {flat_rel} through the receipt",
                               not any(k == cap.name for k, _w in found), f"{found or 'no finding'}"))
                rec["files"] = [row for row in rec.get("files") or [] if row.get("path") != flat_rel]
                Path(t, RECEIPT_REL).write_text(json.dumps(rec), encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()):
                    _n, _pop, found = arm_cap_census(t, KIT)
                checks.append(("...with its receipt row gone", f"{cap.name} named at {home_rel}",
                               any(k == cap.name and home_rel in w for k, w in found), f"{found or 'no finding'}"))
    except (RuntimeError, OSError, subprocess.CalledProcessError) as exc:
        checks.append((name, "the target", False, f"{type(exc).__name__}: {exc}"))
    finally:
        for d in (t, s):
            if d is not None:
                remove_repo(d)
    return print_checks(name, checks)


def run_govkit_source_root_refused(name):
    """`govkit-source-root-refused` (TOOL-dGroundRules-27 S5): `run_govkit` with the source's toplevel
    as both roots and `--help`, which exits 0 if it runs, must raise a RuntimeError naming that root and
    `build_source_snapshot`; a call that returns is a WRONG naming its exit and output."""
    top = derive_source_top()
    try:
        rc, out = run_govkit(top, top, "--help")
        checks = [(name, "the source's own root refused", False, f"the deployer ran: exit {rc} · {out.strip()}")]
    except RuntimeError as exc:
        checks = [(name, f"a RuntimeError naming {top.as_posix()} and build_source_snapshot",
                   top.as_posix() in str(exc) and "build_source_snapshot" in str(exc), str(exc))]
    return print_checks(name, checks)


def run_arms_empty_declared(name):
    """`arms-empty-declared` (TOOL-dGroundRules-25 S26): every ARMS row declares `empty`, `finding` or
    `announce`, and the reason for it; one that does not is a WRONG naming it."""
    return print_checks(name, [(a.name, "declares empty and why", a.empty in ("finding", "announce") and bool(a.why),
                                f"empty = {a.empty!r} · why = {a.why!r}") for a in ARMS])


def run_arms_empty_target(name):
    """`arms-empty-target` (TOOL-dGroundRules-25 S27): `check_policy.py --repo` over a target holding
    one committed README, no policy file and no tracked code: `arm_schema`, `arm_reader_coverage` and
    `arm_mirror_readers` must each print `not graded`. Then the scaffold written as its policy file:
    `arm_schema` must grade the scaffold's keys, a count derived from it, with no finding."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        run_fixture_git(t, "init", "-q")
        (t / "README.md").write_text("An empty target.\n", encoding="utf-8", newline="\n")
        run_fixture_git(t, "add", "-A")
        run_fixture_git(t, "commit", "-q", "-m", "an empty target")
        _rc, out = run_case_argv(t, [sys.executable, str(KIT / "check_policy.py"), "--repo", t.as_posix()])
        for arm in ("arm_schema", "arm_reader_coverage", "arm_mirror_readers"):
            said = render_said(out, f"policy-check: {arm} · ")
            checks.append(("the empty target", arm, said.startswith(f"policy-check: {arm} · not graded · "), said))
        rows = policy.load_catalogue(KIT)
        keys = sum(1 for _ in policy.scan_keys(tomllib.loads(policy.render_scaffold(rows, None)), []))
        write_policy(t, policy.render_scaffold(rows, None))
        _rc, out = run_case_argv(t, [sys.executable, str(KIT / "check_policy.py"), "--repo", t.as_posix()])
        said = render_said(out, "policy-check: arm_schema · ")
        checks.append(("the scaffolded target", f"arm_schema grades the scaffold's {keys} key(s) with no finding",
                       said.startswith(f"policy-check: arm_schema · 0 finding(s) · {keys} key(s) of "), said))
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


# ---- the reader (TOOL-dGroundRules-2) ----------------------------------------------------------

FIXTURE_SECOND = "mirror"
READER_POLICY = '[budgets]\nenforce = "{enforce}"\n\n[runtime]\nagents-in-flight = 3\n'


def write_policy(repo, text):
    Path(repo, POLICY_FILE[0]).mkdir(exist_ok=True)
    Path(repo, *POLICY_FILE).write_text(text, encoding="utf-8", newline="\n")


def build_reader_repo(path, *texts):
    """A git repository at `path` on `main`, one commit per text in order, each holding that text as
    the policy file, or no policy file where the text is None."""
    path.mkdir()
    run_fixture_git(path, "init", "-q")
    run_fixture_git(path, "symbolic-ref", "HEAD", "refs/heads/main")
    for text in texts:
        if text is None:
            Path(path, *POLICY_FILE).unlink(missing_ok=True)
        else:
            write_policy(path, text)
        run_fixture_git(path, "add", "-A")
        run_fixture_git(path, "commit", "-q", "--allow-empty", "-m", "policy")
    return path


def check_run(scenario, what, argv, want, cwd=None, env=None):
    """`argv` run in `cwd` -> (scenario, what, ok, what it observed), `want` judging (exit code,
    stdout, stderr), CR stripped. A program that does not start is exit None."""
    add_argv_reads(argv, cwd)
    try:
        p = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        rc, out, err = p.returncode, p.stdout.replace("\r", ""), p.stderr.replace("\r", "")
    except OSError as exc:
        rc, out, err = None, "", f"{argv[0]} did not run: {exc}"
    seen = f"exit {rc} · stdout {out.strip() or '(none)'!r} · stderr {err.strip() or '(none)'!r}"
    return scenario, what, want(rc, out, err), seen


def check_get(scenario, repo, args, want, env=None, kit=KIT, verb="get"):
    """`<kit>/policy.py <verb> <args>` run in `repo` -> (scenario, what, ok, what it observed), `want`
    judging (exit code, stdout, stderr), CR stripped."""
    return check_run(scenario, f"{verb} " + " ".join(args), [sys.executable, str(kit / "policy.py"), verb, *args],
                     want, repo, env)


def print_checks(name, checks):
    """One `policy-fixture:` line per check, the outcome it observed. -> (assertions, wrong)."""
    for scenario, what, ok, seen in checks:
        print(f"policy-fixture: {name} · {scenario} · {what} · " + (seen if ok else f"WRONG: {seen}"))
    return len(checks), sum(not c[2] for c in checks)


def run_reader_landed(name):
    """The reader at the landed revision. `remote`: a bare remote whose main sets warn and 3, a clone
    with an unpushed commit and a working-tree edit both setting refuse. `two-remote`: two remotes, no
    upstream, GOV_REMOTE unset then naming the second. `no-remote`: local main warn, the tree refuse."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        build_reader_repo(t / "s", READER_POLICY.format(enforce="warn"))
        run_fixture_git(t, "clone", "-q", "--bare", "s", "r.git")
        run_fixture_git(t, "clone", "-q", "-o", FIXTURE_REMOTE, "r.git", "c")
        c = t / "c"
        write_policy(c, READER_POLICY.format(enforce="refuse"))
        run_fixture_git(c, "commit", "-q", "-am", "unpushed")
        write_policy(c, "# an uncommitted edit\n" + READER_POLICY.format(enforce="refuse"))
        tip = (policy.run_git(c, "rev-parse", f"refs/remotes/{FIXTURE_REMOTE}/main") or "").strip()[:8] or "(no tip)"
        checks = [
            check_get("remote", c, ["budgets.enforce"], lambda rc, o, e: rc == 0 and o == "warn\n"),
            check_get("remote", c, ["budgets.enforce", "--rev", "HEAD"], lambda rc, o, e: rc == 0 and o == "refuse\n"),
            check_get("remote", c, ["budgets.enforce", "--explain"],
                      lambda rc, o, e: rc == 0 and f" · file · set in {POLICY_REL} at {tip}," in e),
            check_get("remote", c, ["budgets.enforce", "--rev", "nosuchrev"],
                      lambda rc, o, e: rc == 2 and not o and e.startswith("policy: refused · ") and "nosuchrev" in e),
            check_get("remote", c, ["runtime.agents-in-flite"],
                      lambda rc, o, e: rc == 2 and not o and "catalogue.toml" in e and "not a catalogue key" in e),
            check_get("remote", c, ["budgets."], lambda rc, o, e: rc == 2 and not o and "not one TOML key" in e),
            check_get("remote", c, ["runtime.agents-in-flight"], lambda rc, o, e: rc == 0 and o == "3\n"),
        ]
        w = t / "w"
        w.mkdir()
        run_fixture_git(w, "init", "-q")
        run_fixture_git(w, "symbolic-ref", "HEAD", "refs/heads/main")
        for remote, enforce in ((FIXTURE_REMOTE, "warn"), (FIXTURE_SECOND, "refuse")):
            src = build_reader_repo(t / f"src-{enforce}", READER_POLICY.format(enforce=enforce))
            run_fixture_git(w, "remote", "add", remote, src.as_posix())
            run_fixture_git(w, "fetch", "-q", remote)
        checks += [
            check_get("two-remote", w, ["budgets.enforce"],
                      lambda rc, o, e: rc == 2 and not o and "Name it: export GOV_REMOTE=<remote>." in e),
            check_get("two-remote", w, ["budgets.enforce"], lambda rc, o, e: rc == 0 and o == "refuse\n",
                      env={**os.environ, "GOV_REMOTE": FIXTURE_SECOND}),
        ]
        n = build_reader_repo(t / "n", READER_POLICY.format(enforce="warn"))
        write_policy(n, READER_POLICY.format(enforce="refuse"))
        checks += [
            check_get("no-remote", n, ["budgets.enforce"], lambda rc, o, e: rc == 0 and o == "warn\n"),
            check_get("no-remote", n, ["budgets.enforce", "--explain"],
                      lambda rc, o, e: rc == 0 and "local main" in e and "no remote" in e),
        ]
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def run_reader_parsed(name):
    """The reader parses and never sources: a policy file whose first line is a shell command refuses
    naming line 1, one whose comments carry command substitutions reads its value, and the marker
    either would create by running does not exist after both."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        marker = (t / "marker").as_posix()
        cmd = build_reader_repo(t / "cmd", f"touch {marker}\n" + READER_POLICY.format(enforce="warn"))
        sub = build_reader_repo(t / "sub", f"# $(touch {marker})\nbudgets.enforce = \"warn\"  # `touch {marker}`\n")
        checks = [
            check_get("command-line", cmd, ["budgets.enforce"],
                      lambda rc, o, e: rc == 2 and not o and e.startswith(f"policy: refused · {POLICY_REL}:1 · ")),
            check_get("substitution-comments", sub, ["budgets.enforce"], lambda rc, o, e: rc == 0 and o == "warn\n"),
        ]
        ran = Path(marker).exists()
        checks.append(("marker", "no line of either file ran", not ran, f"the marker {'exists' if ran else 'does not exist'}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


# ---- the resolution order (TOOL-dGroundRules-3) -------------------------------------------------

def run_resolution_order(name):
    """One repository per case, each read at `--rev HEAD`: a key the file sets and one it does not, an
    absent file, a file naming `strict` without and with an override of `hooks.bypass`, its mirror, a
    file declaring `[presets.ours]` over `strict` and naming it, and a copy of this kit carrying
    `presets.py` and no store, whose `budgets.enforce` row carries no default, read where the file
    does not set the key and where it names `strict` (KICK-dKeptSession-2)."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        sets = build_reader_repo(t / "sets", '[budgets]\nenforce = "refuse"\n')
        absent = build_reader_repo(t / "absent", None)
        named = build_reader_repo(t / "named", 'preset = "strict"\n')
        over = build_reader_repo(t / "over", 'preset = "strict"\n\n[hooks]\nbypass = "allowed"\n')
        ours = build_reader_repo(t / "ours", 'preset = "ours"\n\n[presets.ours]\nextends = "strict"\n'
                                             '"hooks.bypass" = "allowed"\n')
        other = build_reader_repo(t / "other", "[runtime]\nagents-in-flight = 3\n")
        kit = t / "kit"
        kit.mkdir()
        for f in (*READER_FILES, policy.CATALOGUE):  # presets.py and no store, for `preset-store-absent`
            (kit / f).write_bytes((KIT / f).read_bytes().replace(b"\r\n", b"\n"))
        write_edit(kit / policy.CATALOGUE, lambda text: set_row_block(
            text, "budgets.enforce", lambda b: re.sub(r"^default = .*\n", "", b, flags=re.M)))
        get = ["--rev", "HEAD", "--explain"]
        checks = [
            check_get("file-sets", sets, ["budgets.enforce", *get],
                      lambda rc, o, e: rc == 0 and o == "refuse\n" and " · file · set in " in e),
            check_get("file-silent", sets, ["runtime.agents-in-flight", *get],
                      lambda rc, o, e: rc == 0 and o == "6\n" and " · default · not set in " in e),
            check_get("file-absent", absent, ["budgets.enforce", *get],
                      lambda rc, o, e: rc == 0 and o == "warn\n" and f" · default · {POLICY_REL} is absent at " in e),
            check_get("preset-named", named, ["hooks.bypass", *get],
                      lambda rc, o, e: rc == 0 and o == "refused\n" and " · preset · preset strict at " in e),
            check_get("preset-named", named, ["--print"], lambda rc, o, e: rc == 0 and json.loads(o)["keys"].get(
                      "hooks.bypass") == {"reason": "preset strict at {rev}", "source": "preset", "value": "refused"},
                      verb="mirror"),
            check_get("preset-overridden", over, ["hooks.bypass", *get],
                      lambda rc, o, e: rc == 0 and o == "allowed\n" and " · file · " in e),
            check_get("preset-declared", ours, ["hooks.bypass", *get],
                      lambda rc, o, e: rc == 0 and o == "allowed\n" and " · preset · preset ours at " in e),
            check_get("preset-declared", ours, ["leases", *get],
                      lambda rc, o, e: rc == 0 and o == "refuse\n" and " · preset · preset ours at " in e),
            check_get("preset-store-absent", named, ["hooks.bypass", "--rev", "HEAD"],
                      lambda rc, o, e: rc == 2 and not o and len(e.splitlines()) == 1
                      and e.startswith("policy: refused · ") and presets.STORE in e, kit=kit),
            check_get("no-default", other, ["budgets.enforce", "--rev", "HEAD"],
                      lambda rc, o, e: rc == 2 and not o and "catalogue.toml" in e
                      and "the row budgets.enforce carries no default" in e, kit=kit),
        ]
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def run_preset_every_key(name):
    """`preset-every-key` (KICK-dKeptSession-2 S3), DA-M10's resolution-order check per shipped preset:
    one repository whose policy file sets only `preset = "<name>"` per preset of the shipped store,
    beside one with no policy file, each read once through `policy.read_revision` at HEAD. Every key
    the preset's assignment holds must read in process through `policy.resolve_read` at its preset
    value with source `preset`; every `never` key but `preset`, which the file sets, must read what
    the absent file reads, value and source, or the same refusal, a placeholder or `*` segment read
    at the concrete segment `fixture`. Its third class (KICK-dKeptSession-34 S2): each row
    `presets.derive_derived_rows` returns whose concrete key the assignment does not hold, `budgets.*`
    read at the census's first cap as one quoted segment as `budgets.resolve_caps` spells it, must
    raise the absent file's `DerivedDefault` refusal, type and reason, never a value or a `preset`
    source; whether the preset assigns such a row is decided at that concrete key, never by its
    name. Any other catalogue row whose concrete key the assignment does not hold is a WRONG naming
    the preset and the key. One line per preset; an empty assignment, an empty `never` list, no
    unassigned derived row or a store holding no preset is a WRONG, never a pass. WHAT IT DOES NOT
    CHECK: a placeholder row at any concrete segment but `fixture`, a cap but the census's first, a
    repository's declared preset, which `resolution-order`'s `preset-declared` reads, and what `get`
    prints; `preset-derived-cap` reads a derived cap through `budgets.py`."""

    def read_outcome(path, read):
        try:
            hit = policy.resolve_read(path, policy.read_catalogue_row(path, read["rows"]), read)
        except policy.Refusal as exc:
            return ("refused", type(exc).__name__, exc.path, exc.line, exc.why)
        return (hit.source, policy.render_json(hit.value))

    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        store = presets.load_presets(KIT)
        rows = policy.load_catalogue(KIT)
        held = presets.derive_never(store)
        never = [n for n in held if n != presets.PRESET_KEY[0]]
        paths = [tuple("fixture" if policy.check_pattern_name(s) else s for s in n.split(".")) for n in never]
        derived = {r["name"] for r in presets.derive_derived_rows(rows, held)}
        cap = policy.render_json(next(iter(budgets.read_cap_census(t)), "fixture"))  # one quoted segment, as resolve_caps reads it
        concrete = {r["name"]: policy.parse_key(f"budgets.{cap}") if r["name"] == "budgets.*" else
                    tuple("fixture" if policy.check_pattern_name(s) else s for s in r["name"].split(".")) for r in rows
                    if r["name"] not in held}
        absent = policy.read_revision(build_reader_repo(t / "absent", None), "HEAD")
        shipped = store.get("preset") if isinstance(store.get("preset"), dict) else {}
        for preset in shipped:
            read = policy.read_revision(build_reader_repo(t / preset, f'preset = "{preset}"\n'), "HEAD")
            assignment = presets.derive_preset_assignment(preset, store, None)
            wrong = [f"{policy.render_dotted(p)} read {seen}" for p, want in assignment.items()
                     if (seen := read_outcome(p, read)) != ("preset", policy.render_json(want))]
            wrong += [f"{policy.render_dotted(p)} read {seen}, the absent file {base}" for p in paths
                      if (seen := read_outcome(p, read)) != (base := read_outcome(p, absent))]
            unheld = {n: p for n, p in concrete.items() if p not in assignment}
            unassigned = [p for n, p in unheld.items() if n in derived]
            wrong += [f"{policy.render_dotted(p)} read {seen}, the absent file {base}" for p in unassigned
                      if (seen := read_outcome(p, read)) != (base := read_outcome(p, absent))
                      or seen[:2] != ("refused", policy.DerivedDefault.__name__)]
            wrong += [f"preset {preset} leaves {n} unassigned, and it is neither a never key nor a derived row"
                      for n in unheld if n not in derived]
            if not assignment or not paths or not unassigned:
                wrong.append(f"a population of 0: {len(assignment)} assigned key(s), {len(paths)} never key(s), "
                             f"{len(unassigned)} unassigned derived row(s)")
            checks.append((preset, f"{len(assignment)} assigned key(s) from the preset, {len(paths)} never key(s) "
                           f"as the absent file, {len(unassigned)} unassigned derived row(s) refused as the absent file",
                           not wrong, "; ".join(wrong[:3]) or "every read as wanted"))
        if not shipped:
            checks.append(("store", "the shipped presets", False, f"{presets.STORE} holds no [preset.<name>] table"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def run_preset_derived_cap(name):
    """`preset-derived-cap` (KICK-dKeptSession-34 S3): a derived cap read through the caps module, its
    one reader, under a preset. Two repositories on `main`, one whose policy file is empty and one
    whose file is `preset = "strict"`, each running this kit's own `budgets.py resolve --explain
    <cap>` for the census's first `switch` row that is no family and whose home is not `limits:`. Each
    must exit 0 with one `<cap>\\t<value>\\t<mode>\\t<source>` row and one `budgets: <cap> ·
    budgets.enforce is <mode> · <reason>` line, the mode `warn` with no preset and `refuse` under
    strict, whose `budgets.enforce` is `refuse`; the two rows must carry one value and one source, so
    the preset writes no value over the cap's derived default. A census holding no such row is a
    WRONG, never a pass. WHAT IT DOES NOT CHECK: any other cap, preset or pinned cap, and a cap's
    value where the file or a home sets one."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks, seen = [], {}
    try:
        cap = next((c.name for c in budgets.read_cap_census(t).values() if c.cls == "switch" and not c.family
                    and c.home.partition(":")[0] != "limits"), None)
        if cap is None:
            checks.append(("census", "a switch cap that is no family and has no limits: home", False,
                           f"{budgets.CENSUS} holds none"))
        for scenario, text, mode in ([] if cap is None else [("empty", "", "warn"), ("strict", 'preset = "strict"\n', "refuse")]):
            repo = build_reader_repo(t / scenario, text)
            checks.append(check_run(
                scenario, f"budgets.py resolve --explain {cap}", [sys.executable, str(KIT / "budgets.py"), "resolve", "--explain", cap],
                lambda rc, o, e, scenario=scenario, mode=mode: seen.setdefault(scenario, o.rstrip("\n").split("\t")) is not None
                and rc == 0 and len(o.splitlines()) == 1 and len(seen[scenario]) == 4 and seen[scenario][0] == cap
                and seen[scenario][2] == mode and len(e.splitlines()) == 1
                and e.startswith(f"budgets: {cap} · budgets.enforce is {mode} · "), repo))
        if cap is not None:
            pair = [seen.get(s, [])[1::2] for s in ("empty", "strict")]
            checks.append(("strict", "the empty file's value and source", pair[0] == pair[1] and len(pair[0]) == 2,
                           f"value and source {pair[1]}, the empty file's {pair[0]}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


# ---- the invalid-file branch (TOOL-dGroundRules-4) ----------------------------------------------

STRICT_FROM = None  # the directory `--fixture --strict-from` names; None prints `on-invalid-strict` NOT RUN
V2_SUFFIX = "-architecture-v2.md"  # v2 is the one file in that directory whose name ends so
PRESETS_HEADING = "\n## [presets]"
PRESETS_HEADER = "| Key | velocity |"
MALFORMED = "this line is not toml\n"


def run_on_invalid_classes(name):
    """One repository per failure class, each read at `--rev HEAD`, V a valid revision and C the one
    after it: absent; malformed after V and with nothing before it, where `arm_on_invalid` reds and
    then, the file made valid, does not; a missing key; an out-of-set value; a key no catalogue row
    matches; `refuse` then malformed; and an out-of-set `policy-file.on-invalid` with and without a
    value of it in V."""
    good = '[budgets]\nenforce = "refuse"\n'
    bad = '[budgets]\nenforce = refuse\n'  # line 2 is no TOML value
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        absent = build_reader_repo(t / "absent", None)
        after = build_reader_repo(t / "after", good, bad)
        alone = build_reader_repo(t / "alone", bad)
        missing = build_reader_repo(t / "missing", '[budgets]\nenforce = "warn"\n')
        oos = build_reader_repo(t / "oos", good, '[budgets]\nenforce = "refuze"\n\n[runtime]\nagents-in-flight = 3\n')
        unknown = build_reader_repo(t / "unknown", good, '[budgets]\nenforce = "warn"\n\n[runtime]\nagents-in-flite = 3\n')
        refuse = build_reader_repo(t / "refuse", '[policy-file]\non-invalid = "refuse"\n', bad)
        never = build_reader_repo(t / "never", '[policy-file]\non-invalid = "refuse"\n', '[policy-file]\non-invalid = "never"\n')
        unset = build_reader_repo(t / "unset", good, '[budgets]\nenforce = "warn"\n\n[policy-file]\non-invalid = "never"\n')
        v = (policy.run_git(after, "rev-parse", "HEAD~1") or "").strip()[:8] or "(no V)"
        get, head = ["--rev", "HEAD", "--explain"], ["--rev", "HEAD"]
        refused = f"policy: refused · {POLICY_REL}:2 · "

        def build_fallback(value, line, *needles):
            return lambda rc, o, e: (rc == 0 and o == value and " · last-valid · " in e
                                     and f"is invalid, line {line}: " in e and all(n in e for n in needles))
        checks = [
            check_get("absent", absent, ["budgets.enforce", *get],
                      lambda rc, o, e: rc == 0 and o == "warn\n" and " · default · " in e),
            check_get("absent", absent, head, lambda rc, o, e: rc == 0 and "is absent at" in o, verb="check"),
            check_get("malformed-after-valid", after, ["budgets.enforce", *get],
                      build_fallback("refuse\n", 2, f"the last valid revision {v}")),
            check_get("malformed-after-valid", after, head,
                      lambda rc, o, e: rc == 0 and f"the last valid revision {v}" in o, verb="check"),
            check_get("malformed-alone", alone, ["budgets.enforce", *head],
                      lambda rc, o, e: rc == 2 and not o and e.startswith(refused) and "no valid revision" in e),
            check_get("malformed-alone", alone, head,
                      lambda rc, o, e: rc == 2 and not o and e.startswith(refused), verb="check"),
            check_get("missing-key", missing, ["runtime.agents-in-flight", *get],
                      lambda rc, o, e: rc == 0 and o == "6\n" and " · default · " in e),
            check_get("out-of-set", oos, ["budgets.enforce", *get], build_fallback("refuse\n", 2, "refuze")),
            check_get("out-of-set", oos, ["runtime.agents-in-flight", *get], build_fallback("6\n", 2, "the catalogue default")),
            check_get("unknown-key", unknown, ["budgets.enforce", *get],
                      build_fallback("refuse\n", 5, "runtime.agents-in-flite: no catalogue row matches")),
            check_get("refuse-then-malformed", refuse, ["budgets.enforce", *head],
                      lambda rc, o, e: rc == 2 and not o and e.startswith(refused) and "on-invalid is refuse" in e),
            check_get("refuse-then-malformed", refuse, head,
                      lambda rc, o, e: rc == 2 and e.startswith(refused) and "on-invalid is refuse" in e, verb="check"),
        ]
        for args, verb in ((["budgets.enforce", *head], "get"), (["policy-file.on-invalid", *head], "get"), (head, "check")):
            checks.append(check_get("on-invalid-out-of-set", never, args,
                                    lambda rc, o, e: rc == 2 and e.startswith(refused) and "on-invalid is refuse" in e, verb=verb))
        checks.append(check_get("on-invalid-out-of-set-unset", unset, ["budgets.enforce", *get], build_fallback("refuse\n", 5)))
        for fixed in (False, True):
            if fixed:
                write_policy(alone, good)
                run_fixture_git(alone, "commit", "-q", "-am", "the file made valid")
            _n, population, findings = arm_on_invalid(alone, KIT)
            ok = not findings if fixed else len(findings) == 1 and findings[0][0] == f"{POLICY_REL}:2"
            checks.append(("malformed-alone" + (", made valid" if fixed else ""), "arm_on_invalid", ok,
                           f"{len(findings)} finding(s) · " + ("; ".join(f"{k}: {w}" for k, w in findings) or population)))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def derive_strict_value(row, cell):
    """A `strict` cell of v2's presets table read as `row` expects: a `, `-separated list for a
    set-valued row, a number for a typed range, the member a closed list spells, else the cell's
    text, which `check_value` then judges."""
    allowed = row.get("allowed")
    t = allowed.get("type") if isinstance(allowed, dict) else None
    if t in policy.SET_TYPES:
        return cell.split(", ")
    if t in policy.COUNT_TYPES or t in policy.DURATION_TYPES:
        for kind in (int, float) if t in policy.DURATION_TYPES else (int,):
            try:
                return kind(cell)
            except ValueError:
                pass
        return cell
    members = allowed if isinstance(allowed, list) else allowed.get("of", []) + allowed.get("or", []) if isinstance(allowed, dict) else []
    return next((m for m in members if (m if isinstance(m, str) else policy.render_toml_value(m)) == cell), cell)


check_same_value = presets.check_same_value  # the one comparison of two policy values, the presets' module's


def derive_strict_population(text, rows):
    """-> (kept {key: strict's value}, excluded [(key, why)], cells) from v2's `[presets]` table, the
    one whose header row opens `| Key | velocity |`. A key is kept when its strict cell, read as its
    catalogue row expects, is a value `check_value` admits and differs from the row's default; every
    other row is excluded with why, and of two keys where one is a dotted prefix of the other, which
    no TOML file can hold together, the longer is kept."""
    parts = text.replace("\r", "").split(PRESETS_HEADING, 1)
    lines = parts[1].split("\n## ", 1)[0].split("\n") if len(parts) == 2 else []
    at = next((i for i, ln in enumerate(lines) if ln.startswith(PRESETS_HEADER)), None)
    if at is None:
        return {}, [], 0
    col = [c.strip() for c in lines[at].strip().strip("|").split("|")].index("strict")
    kept, excluded, cells = {}, [], 0
    for ln in lines[at + 2:]:
        if not ln.startswith("|"):
            break
        row_cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        key, cell = row_cells[0].strip("`"), row_cells[col]
        cells += 1
        if "<" in key or "*" in key:
            excluded.append((key, "a placeholder key, which names no one key to plant"))
            continue
        try:
            row = policy.read_catalogue_row(policy.parse_key(key), rows)
        except policy.Refusal as exc:
            excluded.append((key, f"no catalogue row: {exc.why}"))
            continue
        value = derive_strict_value(row, cell)
        why = policy.check_value(row, value)
        if why:
            excluded.append((key, f"the cell {cell!r} is no value its row admits: {why}"))
        elif check_same_value(value, row.get("default")):
            excluded.append((key, "strict's value is the default, which cannot tell a fallback from a read"))
        else:
            kept[key] = value
    for key in sorted(kept):
        longer = next((k for k in kept if k.startswith(key + ".")), None)
        if longer:
            excluded.append((key, f"a dotted prefix of {longer}, which no TOML file can hold beside it"))
            del kept[key]
    return kept, excluded, cells


def run_on_invalid_strict(name):
    """Strict's value of every derived key, read at a malformed revision after a valid one setting
    each: every read must be strict's value with source `last-valid`, never a default. Without
    `--strict-from` it prints NOT RUN, which is never a pass. v2 is the one file directly in that
    directory whose name ends `-architecture-v2.md`; none, or more than one, is red naming the count."""
    if STRICT_FROM is None:
        print(f"policy-fixture: {name} · NOT RUN · no --strict-from <dir> names the directory holding v2's "
              "architecture record, so strict's values have no source; this is not a pass")
        return 0, 0
    found = sorted(p for p in Path(STRICT_FROM).glob("*" + V2_SUFFIX) if p.is_file())
    if len(found) != 1:
        print(f"policy-fixture: {name} · WRONG: --strict-from {STRICT_FROM} holds {len(found)} file(s) whose "
              f"name ends {V2_SUFFIX}, not one: {', '.join(p.name for p in found) or '(none)'}")
        return 1, 1
    v2 = found[0].as_posix()
    try:
        text = found[0].read_text(encoding="utf-8")
    except OSError as exc:
        print(f"policy-fixture: {name} · WRONG: {v2} does not read: {exc}")
        return 1, 1
    rows = policy.load_catalogue(KIT)
    kept, excluded, cells = derive_strict_population(text, rows)
    print(f"policy-fixture: {name} · {cells} strict cell(s) in {v2} · population {len(kept)} key(s), "
          f"{len(excluded)} excluded")
    for key, why in excluded:
        print(f"policy-fixture: {name} · excluded {key}: {why}")
    if not kept:
        print(f"policy-fixture: {name} · WRONG: the population is empty, so nothing was planted")
        return 1, 1
    plant = "".join(f"{key} = {policy.render_toml_value(v)}\n" for key, v in kept.items())
    wrong = [f"the valid revision is invalid, line {p.line}: {p.key}: {p.why}" for p in policy.validate(plant, rows)]
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        repo = build_reader_repo(t / "strict", plant, plant + MALFORMED)
        for key, value in kept.items():
            try:
                hit = policy.resolve(key, repo, "HEAD")
            except policy.Refusal as exc:
                wrong.append(f"{key} refused: {exc}")
                continue
            if hit.source != "last-valid" or not check_same_value(hit.value, value):
                wrong.append(f"{key} read {policy.render_json(hit.value)} from {hit.source}, "
                             f"not strict's {policy.render_json(value)} from last-valid")
    finally:
        remove_repo(t)
    for w in wrong:
        print(f"policy-fixture: {name} · WRONG: {w}")
    if not wrong:
        print(f"policy-fixture: {name} · each of the {len(kept)} key(s) read strict's value from last-valid "
              f"at the malformed revision")
    return len(kept) + 2, len(wrong)


DERIVED_ROW = '\n[[key]]\nname = "zz.derived"\nallowed = ["a"]\ndefault = { derived = "x" }\nowner = "dGroundRules"\n'


def run_reader_refusals(name):
    """The reader's three refusals of TOOL-dGroundRules-21, one repository each. `on-invalid-utf16`
    (S10): V valid, then C the same file written as UTF-16LE with its BOM, as a PowerShell redirect
    writes it; `get` at C must read V's value from `last-valid`, its reason holding `not UTF-8`.
    `on-invalid-shallow` (S13): V valid, then C malformed, cloned `--depth 1`; `get` at C must refuse
    naming the shallow history, and a full clone fall back to V. `resolution-derived-default` (S12): a
    kit copy at its own path in the repository whose catalogue carries DERIVED_ROW; `get` on it must
    exit 2 naming the row and `a derived default`, and the mirror rendered there hold no such key."""
    good, bad = '[budgets]\nenforce = "refuse"\n', '[budgets]\nenforce = refuse\n'
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        if name == "on-invalid-utf16":
            r = build_reader_repo(t / "u", good)
            Path(r, *POLICY_FILE).write_bytes(b"\xff\xfe" + good.encode("utf-16-le"))
            run_fixture_git(r, "add", "-A")
            run_fixture_git(r, "commit", "-q", "-m", "C, written by a PowerShell redirect")
            checks.append(check_get("C in UTF-16LE", r, ["budgets.enforce", "--rev", "HEAD", "--explain"], lambda rc, o, e:
                                    rc == 0 and o == "refuse\n" and " · last-valid · " in e and "not UTF-8" in e))
        elif name == "on-invalid-bom":
            # TOOL-dGroundRules-25 S30: one valid revision written with a UTF-8 BOM, as an editor or a
            # PowerShell write leaves it. With no earlier revision, a BOM read as invalid would fall
            # to the catalogue default; the file's own value with source `file` is the pass.
            r = build_reader_repo(t / "b", None)
            Path(r, POLICY_FILE[0]).mkdir()
            Path(r, *POLICY_FILE).write_bytes(b"\xef\xbb\xbf" + good.encode("utf-8"))
            run_fixture_git(r, "add", "-A")
            run_fixture_git(r, "commit", "-q", "-m", "a valid file with a BOM")
            checks.append(check_get("a BOM", r, ["budgets.enforce", "--rev", "HEAD", "--explain"], lambda rc, o, e:
                                    rc == 0 and o == "refuse\n" and "policy: budgets.enforce · file · " in e))
            # TOOL-dGroundRules-32 S12: the schema arm and the guard read the BOM-led file as the reader does.
            _n, why, found = arm_schema(r, KIT)
            checks.append(("arm_schema", "no parse failure over the BOM-led file", "did not parse" not in why,
                           f"{why} · {found or 'no finding'}"))
            g, gk = build_guard_repo()
            try:
                Path(g, *POLICY_FILE).write_bytes(b"\xef\xbb\xbf" + GUARD_POLICY.encode("utf-8"))
                run_fixture_git(g, "commit", "-q", "-am", "the policy file written with a BOM")
                for rel, edit in GUARD_PLANTS["guard-admits-raise"][0][1]:
                    Path(g, rel).write_text(edit(Path(g, rel).read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
                    run_fixture_git(g, "add", "--", rel)
                checks.append(check_run("the raise over a BOM", "guard.py --staged", [sys.executable, str(gk / "guard.py"),
                                        "--staged"], lambda rc, o, e: rc == 0 and "policy-guard: admitted · " in o, cwd=g))
            finally:
                remove_repo(g)
        elif name == "on-invalid-shallow":
            src = build_reader_repo(t / "src", good, bad)
            for kind, depth in (("shallow", ["--depth", "1"]), ("full", [])):
                run_fixture_git(t, "clone", "-q", *depth, src.as_uri(), kind)
            # TOOL-dGroundRules-25 S31: the clone is shallow before its read is graded, so the branch is exercised.
            shallow = run_fixture_git(t / "shallow", "rev-parse", "--is-shallow-repository")
            checks.append(("--depth 1", "git rev-parse --is-shallow-repository", shallow == "true",
                           f"is-shallow-repository {shallow}"))
            checks += [check_get("--depth 1", t / "shallow", ["budgets.enforce", "--rev", "HEAD"], lambda rc, o, e:
                                 rc == 2 and not o and "history is shallow at " in e and "fetch more history" in e),
                       check_get("full history", t / "full", ["budgets.enforce", "--rev", "HEAD", "--explain"],
                                 lambda rc, o, e: rc == 0 and o == "refuse\n" and " · last-valid · " in e)]
        else:  # resolution-derived-default
            r = t / "d"
            prefix = (policy.run_git(KIT, "rev-parse", "--show-prefix") or "").strip()
            kit = r / prefix
            kit.mkdir(parents=True)
            for f in (*READER_FILES, policy.CATALOGUE):
                (kit / f).write_bytes((KIT / f).read_bytes().replace(b"\r\n", b"\n"))
            write_edit(kit / policy.CATALOGUE, lambda text: text + DERIVED_ROW)
            write_policy(r, good)
            run_fixture_git(r, "init", "-q")
            run_fixture_git(r, "symbolic-ref", "HEAD", "refs/heads/main")
            run_fixture_git(r, "add", "-A")
            run_fixture_git(r, "commit", "-q", "-m", "a catalogue row with a derived default")
            checks.append(check_get("the derived row", r, ["zz.derived", "--rev", "HEAD"], lambda rc, o, e:
                                    rc == 2 and not o and "zz.derived" in e and "a derived default" in e, kit=kit))
            p = subprocess.run([sys.executable, str(kit / "policy.py"), "mirror", "--print"], cwd=r,
                               capture_output=True)
            try:
                held = json.loads(p.stdout.decode("utf-8")).get("keys", {})
            except ValueError:
                held = None
            checks.append(("the mirror", "rendered with no zz.derived key, and budgets.enforce held",
                           p.returncode == 0 and held is not None and "zz.derived" not in held and "budgets.enforce" in held,
                           f"exit {p.returncode} · {len(held or {})} key(s) · {p.stderr.decode('utf-8', 'replace').strip() or 'no stderr'}"))
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


# `kit-copies`' tracked files, name -> text: the short lists, each red at its second line, then the
# lists, copies and mentions that must stay green (TOOL-dFullSatchel-2, TOOL-dFullSatchel-3).
SHORT_COPIES = {
    "copies/two-lines.test.sh": '#!/usr/bin/env bash\ncp "$KIT/policy.py" \\\n   "$KIT/budgets.py" "$T/"\n',
    "copies/tuple.py": '"""The files a fixture copies."""\nFILES = (\n    "policy.py",\n    "budgets.py",  # and not presets.py\n'
                       '    "catalogue.toml",\n)\n',
    "copies/split.test.sh": '#!/usr/bin/env bash\ncp "$KIT/policy.py" "$KIT/budgets.py" "$T/"\ncp "$KIT/presets.py" "$T/"\n',
    "copies/comment-names.test.sh": '#!/usr/bin/env bash\ncp "$KIT/policy.py" "$KIT/budgets.py" "$T/"  # and not presets.py\n',
    "copies/comment-backslash.test.sh": '#!/usr/bin/env bash\ncp "$KIT/policy.py" "$KIT/budgets.py" "$T/"  # copy \\\n'
                                        'test -f "$T/presets.py"\n',
    "copies/two-backslashes.test.sh": '#!/usr/bin/env bash\ncp "$KIT/policy.py" "$KIT/budgets.py" $T/\\\\\ntest -f "$T/presets.py"\n',
    "copies/open-quote.py": '"""A file that never closes a quote, which raises TokenError."""\n'
                            'FILES = ("policy.py", "budgets.py")\nTEXT = """open\n',
    "copies/bad-dedent.py": '"""A file that dedents to no outer level, which raises IndentationError."""\n'
                            'FILES = ("policy.py", "budgets.py")\nif FILES:\n        READ = True\n    READ = False\n',
}
WHOLE_COPIES = {
    "copies/both.test.sh": 'cp "$KIT/policy.py" "$KIT/budgets.py" \\\n   "$KIT/presets.py" "$T/"\n',
    "copies/neither.test.sh": 'cp "$KIT/policy.py" "$KIT/catalogue.toml" "$T/"\n',
    "copies/pattern.test.sh": 'cp "$KIT"/*.py "$KIT"/*.toml "$T/"\ntest -f "$T/policy.py"\n',
    "copies/comment.test.sh": '# policy.py reads budgets.py\ntrue\n',
    "copies/docstring.py": '"""policy.py reads budgets.py."""\nREAD = True\n',
    "copies/part-of-a-name.test.sh": 'cp "$KIT/check_policy.py" "$KIT/budgets.py" "$T/"\n',
    "copies/trailing.test.sh": 'run_it   # policy.py asks budgets.py\n',
    "copies/quoted-hash.test.sh": 'cp "$KIT/policy.py" "$KIT/budgets.py" "$T/a # b" \\\n   "$KIT/presets.py" "$T/"\n',
    "copies/mid-word-hash.test.sh": 'cp "$KIT/policy.py" "$KIT/budgets.py" $T/a#b "$KIT/presets.py" "$T/"\n',
    "copies/embedded.test.sh": "node - <<'EOF'\n// policy.py asks budgets.py\nrun();\nEOF\n",
    "copies/script.js": '/**\n * policy.py asks budgets.py for the cap\n */\nconst FILES = ["policy.py", "budgets.py"];\n',
}


def run_kit_copies(name):
    """`kit-copies` (TOOL-dFullSatchel-2): `arm_kit_copies` over a repository tracking SHORT_COPIES and
    WHOLE_COPIES names each short list by its file, its first line and the module it leaves out, and
    no other file. An adopter's receipt leaves out the file it records as `engine` and counts it, while
    an `adopter-owned` one stays red; a source-mode receipt, and one that does not parse, each leave
    nothing out (TOOL-dFullSatchel-3). With the short lists untracked it finds nothing over the files
    still tracked; and handed a reader importing one module beside it, it prints one finding naming that
    reader and the count."""
    checks, repo = [], None
    try:
        repo, kit = build_repo(policy.load_catalogue(KIT))
        (repo / "copies").mkdir()
        for rel, text in {**SHORT_COPIES, **WHOLE_COPIES}.items():
            (repo / rel).write_text(text, encoding="utf-8", newline="\n")
        run_fixture_git(repo, "add", "--", "copies")
        verdict, findings = run_arm(ARM["arm_kit_copies"], repo, kit)
        for rel in SHORT_COPIES:
            said = [f"{k}: {w}" for k, w in findings if k.startswith(rel + ":")]
            checks.append(("a short list", f"one finding at {rel}:2 naming presets.py",
                           len(said) == 1 and said[0].startswith(f"{rel}:2: this statement names ") and all(
                               w in said[0] for w in ("and not presets.py", "its kit.toml left out", "in one statement")),
                           "; ".join(said) or f"no finding · {verdict}"))
        for rel in WHOLE_COPIES:
            said = [f"{k}: {w}" for k, w in findings if k.startswith(rel + ":")]
            checks.append(("a control", f"no finding at {rel}", not said, "; ".join(said) or "no finding"))
        troot, (engine, owned) = budgets.derive_tool_root(), ("copies/two-lines.test.sh", "copies/tuple.py")
        write_case_file(repo, posixpath.join(troot, REGISTRY_REL), "")
        receipt = {"schema": 4, "prefix": troot, "kits": ["loop"],
                   "files": [{"path": engine, "kit": "loop", "role": "engine"},
                             {"path": owned, "kit": "loop", "role": "adopter-owned"}]}
        for label, held, k in (("an adopter's receipt", json.dumps(receipt), 1),
                               ("a source-mode receipt", json.dumps({**receipt, "mode": "source"}), 0),
                               ("a receipt that does not parse", "{", 0)):
            write_case_file(repo, RECEIPT_REL, held)
            verdict, findings = run_arm(ARM["arm_kit_copies"], repo, kit)
            red = [f for f in (engine, owned) if any(at.startswith(f + ":") for at, _w in findings)]
            owed, left = ([owned] if k else [engine, owned]), f"{k} file(s) of an installed kit left out"
            checks.append((label, f"red at {' and '.join(owed)}, {left}", red == owed and verdict.endswith(f" · {left}"),
                           f"red at {' and '.join(red) or 'neither'} · {verdict}"))
        Path(repo, RECEIPT_REL).unlink()
        run_fixture_git(repo, "rm", "-q", "--cached", "--", *SHORT_COPIES)
        verdict, findings = run_arm(ARM["arm_kit_copies"], repo, kit)
        # the controls that are not JavaScript, which the arm does not read, nor build_repo's consumer
        left = f"0 finding(s) · {sum(not r.endswith(JS_SUFFIXES) for r in WHOLE_COPIES)} tracked code file(s)"
        checks.append(("the short lists untracked", left, not findings and verdict.startswith(left),
                       "; ".join(f"{k}: {w}" for k, w in findings) or verdict))
        lone = repo / "lone" / "policy.py"
        lone.parent.mkdir()
        lone.write_text("import json\n\n\ndef read():\n    import budgets\n    return json, budgets\n", encoding="utf-8", newline="\n")
        lone.with_name("budgets.py").write_text("CAPS = {}\n", encoding="utf-8", newline="\n")
        verdict, findings = run_arm(ARM["arm_kit_copies"]._replace(run=lambda r, k: arm_kit_copies(r, k, lone)), repo, kit)
        checks.append(("a reader importing one module", "one finding naming the reader and the count",
                       len(findings) == 1 and findings[0][0] == lone.as_posix() and "imports 1 module(s)" in findings[0][1]
                       and verdict.startswith("1 finding(s) · "), "; ".join(f"{k}: {w}" for k, w in findings) or verdict))
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    finally:
        if repo is not None:
            remove_repo(repo)
    return print_checks(name, checks)


READER_REFUSAL_CASES = ("on-invalid-utf16", "on-invalid-bom", "on-invalid-shallow", "resolution-derived-default")


# ---- the JSON mirror (TOOL-dGroundRules-5) ------------------------------------------------------

AGENTS_KEY = "runtime.agents-in-flight"
CONSUMER_FILE = ("consumer", "consumer.js")
# Its comment names the mirror, which `arm_mirror_readers` must not read as a read (TOOL-dGroundRules-21 AC18).
CONSUMER_TEXT = ("// A consumer outside the policy kit: it reads policy through the helper, never policy.json itself.\n"
                 "const { readPolicy } = require(@helper@);\n"
                 f"module.exports = () => readPolicy({json.dumps(AGENTS_KEY)}).value;\n")
DIRECT_READER = 'module.exports = () => JSON.parse(require("fs").readFileSync(".governance/policy.json", "utf8"));\n'
LANDED_POLICY = '[policy-file]\non-invalid = "{on}"\n\n[runtime]\nagents-in-flight = {n}\n'


def seed_mirror_hand_edited(repo, kit, rows):
    """The working-tree mirror's agents-in-flight value set to 8, its blob ids kept."""
    path = Path(repo, *MIRROR_FILE)
    doc = json.loads(path.read_bytes())
    doc["keys"][AGENTS_KEY]["value"] = 8
    path.write_bytes((json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii"))
    return AGENTS_KEY, "differs from the render"


def seed_mirror_absent(repo, kit, rows):
    Path(repo, *MIRROR_FILE).unlink()
    return policy.MIRROR_REL, "absent"


def seed_mirror_direct_reader(repo, kit, rows):
    """The tracked consumer outside the kit made to read the mirror with readFileSync."""
    Path(repo, *CONSUMER_FILE).write_text(DIRECT_READER, encoding="utf-8", newline="\n")
    return "/".join(CONSUMER_FILE), "reads policy.json"


def seed_adapter_default(repo, _kit, rows, key=None):
    """A tracked module outside the kit whose table holds `key`, or the first catalogue key with a default, at a value no catalogue row
    gives, its key spelled by a constant as a kit spells one; -> the finding's key and what it says."""
    known = next(r["name"] for r in rows if "default" in r)
    f = Path(repo, "consumer", "defaults.py")
    f.write_text(f'THE_KEY = "{key or known}"\n{DEFAULTS_TABLE} = {{THE_KEY: "planted"}}\n', encoding="utf-8", newline="\n")
    run_fixture_git(repo, "add", "--", f.relative_to(repo).as_posix())
    return key or known, "no catalogue row names this key" if key else "its default reads 'planted'"


def build_landed_repo(rows):
    """build_repo's fixture with this kit's MIRROR_KIT_FILES, the reader, policy-mirror.js, policy-shim.sh
    and the preset store with its module, copied beside its catalogue and committed with no mirror, its
    remote moved to a bare repository. -> (repo, kit, bare)."""
    repo, kit = build_repo(rows)
    for f in MIRROR_KIT_FILES:
        (kit / f).write_bytes((KIT / f).read_bytes().replace(b"\r\n", b"\n"))
    Path(repo, *MIRROR_FILE).unlink()
    bare = Path(tempfile.mkdtemp(prefix="pol-"))
    run_fixture_git(bare, "init", "-q", "--bare")
    run_fixture_git(repo, "remote", "set-url", FIXTURE_REMOTE, bare.as_posix())
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "the mirror helper")
    return repo, kit, bare


def set_landed(repo, on, n, render):
    """One commit on main whose policy file sets `policy-file.on-invalid` and agents-in-flight, carrying,
    when `render`, the mirror rendered at the commit before it; pushed, so the remote's main is L. -> L8."""
    if render:
        Path(repo, *MIRROR_FILE).write_bytes(policy.render_mirror(repo, "HEAD"))
    write_policy(repo, LANDED_POLICY.format(on=on, n=n))
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "--allow-empty", "-m", "landed")
    run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
    return (policy.run_git(repo, "rev-parse", "HEAD") or "").strip()[:8]


def run_mirror_landed(name):
    """The helper over a landed revision L in a bare remote. `mirror-worktree-loosened`: L sets the
    limit to 2 with its fresh mirror, the working-tree mirror says 8, and a fixture hook asked for 3
    must refuse. `mirror-stale-last-valid`: L sets 3 and carries the mirror rendered at 2, read as 3
    with a reason opening `mirror stale at`. `mirror-stale-refuse`: the same under `refuse`, a refusal
    naming the mirror, which `arm_mirror_landed` reds. `mirror-absent-refuse`: L carries no mirror,
    refused under `refuse`, then read as the reader reads it under `last-valid`.
    `mirror-commit-rewrite` (TOOL-dGroundRules-65): `mirror --write` at A, committed as B, and B
    rewritten by `git commit-tree` over its tree and parents into B', as `--prepare` folds a merge:
    `mirror --check` fresh at B and at B', and the helper reading B' as L fills `{rev}` with L8.
    `mirror-landed-merge` (TOOL-dGroundRules-14): main with its fresh mirror pushed as L, a branch b
    setting budgets.enforce, b merged --no-ff onto main detached, `mirror --write` over the merge, and
    `commit-tree` over the written tree with parents main and b, pushed as main: at that rewrite
    `mirror --check` is fresh, `arm_mirror_parity` finds nothing, and the helper reads the key from
    the mirror with no `mirror stale at`. `mirror-presets-stale` (KICK-dKeptSession-40): the copy given
    this kit's store and its module, a policy file naming strict under `last-valid`, its fresh mirror
    pushed as L, then strict's `hooks.bypass` set to `allowed` in the store alone and pushed: the helper
    reads the mirror stale and answers `allowed`, and the copy's `mirror --print` records the store
    under `legacy_blobs`. `mirror-pre-unit-stale` (KICK-dKeptSession-49): a policy file naming strict
    under `last-valid` and, pushed as L, a mirror rendered at HEAD with the store's key taken out of
    `legacy_blobs`, as a render before the store joined writes it: the helper reads it stale and
    answers `refused` with the store unchanged, then `allowed` once strict's `hooks.bypass` is set so
    in the store alone and pushed. `mirror-legacy-expected` (KICK-dKeptSession-62 S24): the same policy
    file and, pushed as L, a mirror rendered at HEAD with `.agent-cap.conf`'s key taken out of
    `legacy_blobs`: the helper reads it stale, never fresh, and answers `refused` through the reader.
    `mirror-linked-worktree` (TOOL-aKindredCheckout-1): a fresh mirror pushed as L and a linked worktree
    of the repository, each checkout carrying the kit: the primary's helper over the worktree and the
    worktree's over the primary read it fresh, a separate clone's helper reads it stale, the primary's
    over a link from outside the repository to its kit directory reads it fresh, and the primary's over
    the worktree reads it stale once the store alone is changed and pushed. `mirror-landed-once`
    (TOOL-aSharedAnswer-1): one node process reads three keys and calls `readLandedRevision` over a stale
    L, then over a linked worktree of the repository, then over a clone holding an earlier L whose first
    lookup is refused: the shim's `landed` starts once for the repository, once for the worktree's own
    top and twice for the clone, and each answer names its own repository's L. The first id read over the
    repository fails, so each `cat-file` form starts twice there, and `rev-parse` starts once for the
    repository and once for the kit's directory (TOOL-aBusyIdler-2). The clone's L carries no mirror and its
    id reads are answered with exit 0, so two keys read over it start each `cat-file` form twice too: an
    absent mirror is never kept. No landing during the process and no checkout read that fails once is staged here.
    A failed git step is a WRONG naming the step."""
    rows = policy.load_catalogue(KIT)
    repo, kit, bare = build_landed_repo(rows)
    scratch = [repo, bare]
    try:
        helper = ["node", str(kit / "policy-mirror.js"), "get", AGENTS_KEY, "--repo", str(repo)]
        what, at_l = "policy-mirror.js get " + AGENTS_KEY, "at L"
        refused = f"policy: refused · {policy.MIRROR_REL}:0 · "
        checks = []
        if name == "mirror-worktree-loosened":
            set_landed(repo, "last-valid", 2, False)
            set_landed(repo, "last-valid", 2, True)
            mirror = Path(repo, *MIRROR_FILE)
            doc = json.loads(mirror.read_bytes())
            doc["keys"][AGENTS_KEY]["value"] = 8
            mirror.write_bytes((json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii"))
            # The roles kit's spawn-guard.js beside the kit copy, its settings at 3 (TOOL-dGroundRules-10):
            # rule 7 must read L's limit of 2, never the working-tree mirror's 8 (TOOL-dBoundRoles-25 moved it).
            hook = write_hook_copies(repo)
            write_settings(repo, render_limit_env(3))
            checks += [check_hook_call(at_l, "spawn-guard.js rule 7 with settings at 3", hook, render_spawn(repo, "u3"),
                                       lambda rc, err: rc == 2 and render_limit_seen("Agent", 2) in err),
                       check_run(at_l, what, helper, lambda rc, o, e: rc == 0 and o == "2\n")]
        elif name == "mirror-stale-last-valid":
            set_landed(repo, "last-valid", 2, False)
            at = set_landed(repo, "last-valid", 3, True)
            checks.append(check_run(at_l, what + " --explain", helper + ["--explain"], lambda rc, o, e: rc == 0
                                    and o == "3\n" and f"policy: {AGENTS_KEY} · file · mirror stale at {at}; " in e))
        elif name == "mirror-stale-refuse":
            set_landed(repo, "last-valid", 2, False)
            at = set_landed(repo, "refuse", 3, True)
            checks.append(check_run(at_l, what, helper, lambda rc, o, e: rc == 2 and not o
                                    and e.startswith(f"{refused}stale at {at}; policy-file.on-invalid is refuse")))
        elif name == "mirror-commit-rewrite":
            # Once per reason kind (TOOL-dGroundRules-25 S1), each builder's reason rendered at A: a
            # file setting the key, a file present without it, the file absent, and an invalid file
            # over a valid ancestor, the `last-valid` kind, so a builder naming the rendered commit
            # reds the kind that exercises it.
            cli = [sys.executable, str(kit / "policy.py"), "mirror"]
            kinds = (("file", LANDED_POLICY.format(on="last-valid", n=3)),
                     ("default, the file present without the key", '[budgets]\nenforce = "warn"\n'),
                     ("default, the file absent", None),
                     ("last-valid", LANDED_POLICY.format(on="last-valid", n=3)), ("last-valid", MALFORMED))
            for kind, text in kinds:
                if text is None:
                    Path(repo, *POLICY_FILE).unlink()
                else:
                    write_policy(repo, text)
                run_fixture_git(repo, "add", "-A")
                run_fixture_git(repo, "commit", "-q", "--allow-empty", "-m", f"A, the policy file of kind {kind}")
                if text == LANDED_POLICY.format(on="last-valid", n=3) and kind == "last-valid":
                    continue  # the valid ancestor the invalid file falls back to
                checks.append(check_run(f"{kind} · A", "policy.py mirror --write", cli + ["--write"],
                                        lambda rc, o, e: rc == 0 and o.startswith("policy: mirror written"), cwd=repo))
                run_fixture_git(repo, "add", "--", policy.MIRROR_REL)
                run_fixture_git(repo, "commit", "-q", "-m", "the mirror, rendered at its parent")
                b = run_fixture_git(repo, "rev-parse", "HEAD")
                parents = run_fixture_git(repo, "rev-parse", "HEAD^@").split()
                rewrite = run_fixture_git(repo, "commit-tree", f"{b}^{{tree}}", *(a for p in parents for a in ("-p", p)),
                                          "-m", "the mirror, rewritten by commit-tree")
                checks.append((f"{kind} · B'", "a new commit over B's tree and parents", rewrite != b,
                               f"B {b[:8]} · B' {rewrite[:8]}"))
                for at, sha in (("B, the commit carrying the mirror", b), ("B', its commit-tree rewrite", rewrite)):
                    run_fixture_git(repo, "reset", "-q", "--hard", sha)
                    checks.append(check_run(f"{kind} · {at}", "policy.py mirror --check", cli + ["--check"],
                                            lambda rc, o, e: rc == 0 and o == "policy: mirror fresh\n", cwd=repo))
            run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
            checks.append(check_run("B' landed as L", what + " --explain", helper + ["--explain"], lambda rc, o, e:
                                    rc == 0 and f"at {rewrite[:8]}, the landed revision" in e and "{rev}" not in e))
        elif name == "mirror-landed-merge":
            # The landing's order (TOOL-dGroundRules-14), as push-main.sh --prepare runs it: b merged
            # --no-ff onto main detached, the mirror written again over the merge, the merge rewritten by
            # commit-tree over its own parents, and the rewrite pushed as main.
            cli = [sys.executable, str(kit / "policy.py"), "mirror"]
            msg, rewrite, step = "merge: land b onto main", None, "main committed with its mirror, pushed as L"
            try:
                Path(repo, *MIRROR_FILE).write_bytes(policy.render_mirror(repo, "HEAD"))
                run_fixture_git(repo, "add", "--", policy.MIRROR_REL)
                run_fixture_git(repo, "commit", "-q", "-m", "main, its mirror fresh")
                run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
                step = "1, budgets.enforce committed on branch b"
                run_fixture_git(repo, "checkout", "-q", "-b", "b")
                write_edit(Path(repo, *POLICY_FILE), lambda t: t.replace('enforce = "warn"\n', 'enforce = "refuse"\n'))
                run_fixture_git(repo, "commit", "-q", "-am", "the branch being landed")
                step = "2, b merged --no-ff onto main, detached"
                run_fixture_git(repo, "checkout", "-q", "--detach", "main")
                run_fixture_git(repo, "merge", "-q", "--no-ff", "b", "-m", msg)
                checks.append(check_run("the merge", "policy.py mirror --write", cli + ["--write"],
                                        lambda rc, o, e: rc == 0 and o.startswith("policy: mirror written"), cwd=repo))
                step = "4, the merge rewritten by commit-tree over its parents"
                run_fixture_git(repo, "add", "-A")
                rewrite = run_fixture_git(repo, "commit-tree", run_fixture_git(repo, "write-tree"),
                                          "-p", "main", "-p", "b", "-m", msg)
                run_fixture_git(repo, "update-ref", "--no-deref", "HEAD", rewrite)
                step = "5, the rewrite pushed as main"
                run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "HEAD:refs/heads/main")
            except subprocess.CalledProcessError as exc:
                checks.append((f"step {step}", "the replay", False,
                               f"git exited {exc.returncode}: {(exc.stderr or '').strip() or '(no stderr)'}"))
                rewrite = None
            if rewrite:
                at = "the rewrite"
                checks.append(check_run(at, "policy.py mirror --check", cli + ["--check"],
                                        lambda rc, o, e: rc == 0 and o == "policy: mirror fresh\n", cwd=repo))
                _n, population, findings = arm_mirror_parity(repo, kit)
                checks.append((at, "arm_mirror_parity", not findings, f"{len(findings)} finding(s) · "
                               + ("; ".join(f"{k}: {w}" for k, w in findings) or population)))
                checks.append(check_run(at + " landed as L", "policy-mirror.js get budgets.enforce --explain",
                                        ["node", str(kit / "policy-mirror.js"), "get", "budgets.enforce", "--repo",
                                         str(repo), "--explain"], lambda rc, o, e: rc == 0 and o == "refuse\n"
                                        and " · file · mirror " not in e and f"at {rewrite[:8]}, the landed revision" in e))
        elif name == "mirror-stale-legacy":
            # TOOL-dGroundRules-21 S17: the mirror fresh on its policy and catalogue blobs, then a landing
            # that changes `.agent-cap.conf` alone; the mirror's legacy blob no longer matches L.
            set_landed(repo, "last-valid", 3, False)
            Path(repo, *MIRROR_FILE).write_bytes(policy.render_mirror(repo, "HEAD"))
            run_fixture_git(repo, "add", "--", policy.MIRROR_REL)
            run_fixture_git(repo, "commit", "-q", "-m", "the mirror, fresh")
            Path(repo, policy.LEGACY_FANOUT).write_text("FANOUT_CAP=2\n", encoding="utf-8", newline="\n")
            run_fixture_git(repo, "add", "--", policy.LEGACY_FANOUT)
            run_fixture_git(repo, "commit", "-q", "-m", "a conf-only landing")
            run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
            at = run_fixture_git(repo, "rev-parse", "HEAD")[:8]
            checks.append(check_run(at_l, what + " --explain", helper + ["--explain"], lambda rc, o, e: rc == 0
                                    and o == "2\n" and f" · mirror stale at {at}; " in e))
        elif name == "mirror-presets-stale":
            # KICK-dKeptSession-40 S2: the preset store a recorded input. The copy carries the store and
            # its module, MIRROR_KIT_FILES, its policy file names strict, and the mirror is fresh at L;
            # then a landing that changes strict's hooks.bypass in the store alone.
            write_policy(repo, 'preset = "strict"\n' + LANDED_POLICY.format(on="last-valid", n=3))
            run_fixture_git(repo, "add", "-A")
            run_fixture_git(repo, "commit", "-q", "-m", "the store, and a policy file naming strict")
            Path(repo, *MIRROR_FILE).write_bytes(policy.render_mirror(repo, "HEAD"))
            run_fixture_git(repo, "add", "--", policy.MIRROR_REL)
            run_fixture_git(repo, "commit", "-q", "-m", "the mirror, fresh")
            run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
            write_edit(kit / presets.STORE, lambda t: set_preset_block(t, "strict", lambda b: re.sub(
                r'(?m)^"hooks\.bypass" = .*$', '"hooks.bypass" = "allowed"', b)))
            run_fixture_git(repo, "add", "-A")
            run_fixture_git(repo, "commit", "-q", "-m", "a store-only landing")
            run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
            at = run_fixture_git(repo, "rev-parse", "HEAD")[:8]
            bypass = ["node", str(kit / "policy-mirror.js"), "get", "hooks.bypass", "--repo", str(repo), "--explain"]
            checks.append(check_run(at_l, "policy-mirror.js get hooks.bypass --explain", bypass, lambda rc, o, e: rc == 0
                                    and o == "allowed\n" and f"policy: hooks.bypass · preset · mirror stale at {at}; " in e))
            # AC3: the render the copy's own CLI prints records the store beside the two legacy inputs;
            # the line names the recorded inputs, never the render's whole bytes.
            inputs, recorded = {policy.LEGACY_FANOUT, policy.OVERLAY_REL, policy.derive_kit_rel(presets.STORE)}, []
            scenario, what, ok, seen = check_run(
                at_l, "policy.py mirror --print", [sys.executable, str(kit / "policy.py"), "mirror", "--print"],
                lambda rc, o, e: rc == 0 and not recorded.extend(sorted(json.loads(o).get("legacy_blobs") or {}))
                and inputs <= set(recorded), cwd=repo)
            checks.append((scenario, what, ok, seen.split(" · stdout ")[0] + " · legacy_blobs " + ", ".join(recorded)
                           if recorded else seen))
        elif name == "mirror-pre-unit-stale":
            # KICK-dKeptSession-49 S1: the reader takes the inputs it compares from its own code. A
            # mirror rendered before the store joined its inputs records no store key, so it reads stale
            # whether or not the store moved; a reader listing the mirror's own keys reads it fresh.
            write_policy(repo, 'preset = "strict"\n' + LANDED_POLICY.format(on="last-valid", n=3))
            run_fixture_git(repo, "add", "-A")
            run_fixture_git(repo, "commit", "-q", "-m", "a policy file naming strict")
            doc = json.loads(policy.render_mirror(repo, "HEAD"))
            del doc["legacy_blobs"][policy.derive_kit_rel(presets.STORE)]
            Path(repo, *MIRROR_FILE).write_bytes(
                (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii"))
            run_fixture_git(repo, "add", "--", policy.MIRROR_REL)
            run_fixture_git(repo, "commit", "-q", "-m", "a pre-unit mirror, the store's key omitted")
            run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
            bypass = ["node", str(kit / "policy-mirror.js"), "get", "hooks.bypass", "--repo", str(repo), "--explain"]
            for store, value in (("the store unchanged", "refused"), ("the store changed", "allowed")):
                if value == "allowed":
                    write_edit(kit / presets.STORE, lambda t: set_preset_block(t, "strict", lambda b: re.sub(
                        r'(?m)^"hooks\.bypass" = .*$', '"hooks.bypass" = "allowed"', b)))
                    run_fixture_git(repo, "add", "-A")
                    run_fixture_git(repo, "commit", "-q", "-m", "a store-only landing")
                    run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
                at = run_fixture_git(repo, "rev-parse", "HEAD")[:8]
                checks.append(check_run(f"{at_l}, {store}", "policy-mirror.js get hooks.bypass --explain", bypass,
                                        lambda rc, o, e, value=value, at=at: rc == 0 and o == f"{value}\n"
                                        and f"policy: hooks.bypass · preset · mirror stale at {at}; " in e))
        elif name == "mirror-legacy-expected":
            # KICK-dKeptSession-62 S24: the repository-relative inputs are the reader's own list too. A
            # mirror whose `legacy_blobs` lacks `.agent-cap.conf` reads stale with nothing changed since its
            # render; a reader comparing only the keys the mirror records reads it fresh.
            write_policy(repo, 'preset = "strict"\n' + LANDED_POLICY.format(on="last-valid", n=3))
            run_fixture_git(repo, "add", "-A")
            run_fixture_git(repo, "commit", "-q", "-m", "a policy file naming strict")
            doc = json.loads(policy.render_mirror(repo, "HEAD"))
            del doc["legacy_blobs"][policy.LEGACY_FANOUT]
            Path(repo, *MIRROR_FILE).write_bytes(
                (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii"))
            run_fixture_git(repo, "add", "--", policy.MIRROR_REL)
            run_fixture_git(repo, "commit", "-q", "-m", "a mirror missing its .agent-cap.conf key")
            run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
            at = run_fixture_git(repo, "rev-parse", "HEAD")[:8]
            bypass = ["node", str(kit / "policy-mirror.js"), "get", "hooks.bypass", "--repo", str(repo), "--explain"]
            checks.append(check_run(at_l, "policy-mirror.js get hooks.bypass --explain", bypass,
                                    lambda rc, o, e: rc == 0 and o == "refused\n"
                                    and f"policy: hooks.bypass · preset · mirror stale at {at}; " in e))
        elif name == "mirror-linked-worktree":
            # TOOL-aKindredCheckout-1: the reader in one worktree over another of the same repository
            # finds the kit at its own checkout's place, so a fresh mirror reads fresh both ways; a
            # separate clone's reader does not, and a moved preset store still reads stale.
            set_landed(repo, "last-valid", 2, False)
            at = set_landed(repo, "last-valid", 2, True)
            tree = repo / ".claude" / "worktrees" / "w"
            clone = Path(tempfile.mkdtemp(prefix="pol-"))
            scratch.append(clone)
            run_fixture_git(repo, "worktree", "add", "-q", "--detach", str(tree))
            run_fixture_git(repo, "clone", "-q", "-b", "main", str(bare), str(clone / "c"))
            place = kit.relative_to(repo)

            def check_reader(scenario, reader, over, want):
                return check_run(scenario, what + " --explain", ["node", str(reader / place / "policy-mirror.js"), "get",
                                 AGENTS_KEY, "--repo", str(over), "--explain"],
                                 lambda rc, o, e: rc == 0 and o == "2\n" and want(e))

            def check_fresh(e):
                return "mirror stale at" not in e and "mirror absent at" not in e

            checks += [check_reader("the primary's reader over the worktree", repo, tree, check_fresh),
                       check_reader("the worktree's reader over the primary", tree, repo, check_fresh),
                       check_reader("a separate clone's reader over the primary", clone / "c", repo,
                                    lambda e: f"mirror stale at {at}; " in e)]
            link = clone / "link"  # outside the repository, so a climb from the link's own place misses it
            if os.name == "nt":
                import _winapi
                _winapi.CreateJunction(str(kit), str(link))
            else:
                link.symlink_to(kit, target_is_directory=True)
            try:
                checks.append(check_reader("the primary's reader over a link to its subdirectory", repo, link, check_fresh))
            finally:
                os.unlink(link)  # the link alone, before any cleanup could follow it
            write_edit(kit / presets.STORE, lambda t: t + "# a store-only landing\n")
            store = (place / presets.STORE).as_posix()
            run_fixture_git(repo, "add", "--", store)  # never -A, which would stage the worktree
            run_fixture_git(repo, "commit", "-q", "-m", "a store-only landing")
            run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
            moved = run_fixture_git(repo, "rev-parse", "HEAD")[:8]
            checks.append(check_reader("the primary's reader over the worktree, the store changed", repo, tree,
                                       lambda e: f"mirror stale at {moved}; " in e))
        elif name == "mirror-landed-once":
            # TOOL-aSharedAnswer-1: the reader keeps each landed revision for the life of its process, one
            # per top. `spawnSync` is wrapped before the reader loads, since it destructures it at load; the
            # wrapper counts the `landed` starts per top and refuses the clone's first one. It counts the git
            # reads over the repository and the kit's own directory too, and answers the first id read over
            # the repository with exit 128, which must not be kept (TOOL-aBusyIdler-2). The clone's `cat-file`
            # starts are counted apart, since its absent mirror must not be kept either. Its id reads are
            # answered with exit 0: this reader's kit lies outside the clone, a path git refuses with exit 128,
            # and that failure alone would keep the counts at two.
            first = set_landed(repo, "last-valid", 2, False)
            clone = Path(tempfile.mkdtemp(prefix="pol-"))
            scratch.append(clone)
            run_fixture_git(repo, "clone", "-q", "-b", "main", str(bare), str(clone / "c"))
            at = set_landed(repo, "last-valid", 3, True)
            tree = repo / ".claude" / "worktrees" / "w"  # after the last set_landed, whose add -A would stage it
            run_fixture_git(repo, "worktree", "add", "-q", "--detach", str(tree))
            tops = [run_fixture_git(d, "rev-parse", "--show-toplevel").strip() for d in (repo, clone / "c", tree)]
            planted, out = "policy: refused · planted", []
            script = """
const cp = require("child_process"), path = require("path");
const [reader, repo, clone, tree, planted, agents] = process.argv.slice(1);
const real = cp.spawnSync, starts = Object.fromEntries([repo, clone, tree].map((t) => [path.resolve(t), 0]));
const reads = { checkout: 0, own: 0, mirror: 0, ids: 0 }, cloned = { mirror: 0, ids: 0 };
const countRead = (args, top) => {
  if (args[0] === "rev-parse" && !(top in starts)) reads.own += 1;
  const seen = top === path.resolve(repo) ? reads : top === path.resolve(clone) ? cloned : {};
  const kind = args[0] === "rev-parse" ? "checkout" : args[0] !== "cat-file" ? "" : args[1] === "blob" ? "mirror" : "ids";
  if (kind in seen) seen[kind] += 1;
  const status = kind !== "ids" ? null : seen === cloned ? 0 : seen === reads && reads.ids === 1 ? 128 : null;
  return status === null ? null : { status, signal: null, stdout: "", stderr: "" };
};
cp.spawnSync = (cmd, args, opts) => {
  if (!Array.isArray(args) || !opts || !opts.cwd) return real(cmd, args, opts);
  const top = path.resolve(opts.cwd);
  if (args[1] !== "landed") return countRead(args, top) || real(cmd, args, opts);
  starts[top] += 1;
  if (top === path.resolve(clone) && starts[top] === 1) return { status: 2, signal: null, stdout: "", stderr: planted + "\\n" };
  return real(cmd, args, opts);
};
const { readPolicy, readLandedRevision } = require(reader);
const reasons = [agents, "budgets.enforce", "prompts.author"].map((key) => readPolicy(key, { repo }).reason);
const landed = readLandedRevision(path.resolve(repo));
const linked = readLandedRevision(tree);
let refusal = "";
try { readLandedRevision(clone); } catch (e) { refusal = e.message; }
const other = readPolicy(agents, { repo: clone });
readPolicy("budgets.enforce", { repo: clone });
console.log(JSON.stringify({ reasons, landed, linked, refusal, other, reads, cloned, starts: Object.values(starts) }));
"""
            checks.append(check_run("one process over both repositories", "node -e over policy-mirror.js",
                                    ["node", "-e", script, str(kit / "policy-mirror.js"), *tops, planted, AGENTS_KEY],
                                    lambda rc, o, e: rc == 0 and not out.append(o)))
            try:
                got = json.loads(out[0])
            except (IndexError, ValueError):
                got = {}  # the run failed or printed no JSON: every line below is WRONG, never skipped
            starts, reasons, other = got.get("starts"), got.get("reasons") or [], got.get("other") or {}
            reads, cloned = got.get("reads") or {}, got.get("cloned") or {}
            checks += [
                ("three keys and one native-path call", "policy-shim.sh landed started once",
                 bool(starts) and starts[0] == 1, f"starts, the repository, the clone, the worktree: {starts}"),
                ("three keys over the repository", "git rev-parse started once", reads.get("checkout") == 1,
                 f"starts {reads.get('checkout')}"),
                ("every key read, the kit's directory", "git rev-parse started once", reads.get("own") == 1,
                 f"starts {reads.get('own')}"),
                ("three keys, the first id read refused", "git cat-file blob started twice", reads.get("mirror") == 2,
                 f"starts {reads.get('mirror')}"),
                ("three keys, the first id read refused", "git cat-file --batch-check started twice",
                 reads.get("ids") == 2, f"starts {reads.get('ids')}"),
                ("a linked worktree, its own top", "policy-shim.sh landed started once, at the repository's L",
                 bool(starts) and starts[2] == 1 and got.get("linked", "").startswith(at),
                 f"L {at} · starts {starts} · {got.get('linked')}"),
                ("the kept revision is stale", "all three reasons open `mirror stale at` its L", len(reasons) == 3
                 and all(r.startswith(f"mirror stale at {at}; ") for r in reasons)
                 and got.get("landed", "").startswith(at), f"L {at} · {reasons}"),
                ("the clone, at its own L", "its reason opens `mirror absent at` that L", first != at
                 and other.get("reason", "").startswith(f"mirror absent at {first}; "), f"L {first} · {other}"),
                ("the clone's first lookup refused", "thrown, never kept, the shim started again",
                 got.get("refusal") == planted and starts[1] == 2 and other.get("value") == 2,
                 f"refusal {got.get('refusal')!r} · starts {starts} · then {other.get('value')}"),
                ("two keys over the clone, its mirror absent", "git cat-file blob started twice",
                 cloned.get("mirror") == 2, f"starts {cloned.get('mirror')}"),
                ("two keys over the clone, its mirror absent", "git cat-file --batch-check started twice",
                 cloned.get("ids") == 2, f"starts {cloned.get('ids')}")]
        elif name == "mirror-shim-exit-one":
            # TOOL-dGroundRules-21 S16: every shim outcome but exit 0 and its own refusal is a PolicyRefusal
            # naming the status, never an undefined value or another throw.
            set_landed(repo, "last-valid", 3, False)
            shim = kit / "policy-shim.sh"
            enforce = ["node", str(kit / "policy-mirror.js"), "get", "budgets.enforce", "--repo", str(repo)]
            for label, body in (("a shim exiting 1", "exit 1\n"), ("a shim killed by a signal", "kill -9 $$\n")):
                shim.write_text("#!/usr/bin/env bash\necho planted >&2\n" + body, encoding="utf-8", newline="\n")
                checks.append(check_run(label, "policy-mirror.js get budgets.enforce", enforce, lambda rc, o, e: rc == 2
                                        and not o and e.startswith(refused) and "policy-shim.sh landed failed: status " in e))
        else:  # mirror-absent-refuse
            at = set_landed(repo, "refuse", 3, False)
            checks.append(check_run(at_l, what + " under refuse", helper, lambda rc, o, e: rc == 2 and not o
                                    and e.startswith(f"{refused}absent at {at}; policy-file.on-invalid is refuse")))
            at = set_landed(repo, "last-valid", 3, False)
            want = render_get(policy.resolve(AGENTS_KEY, repo).value)
            checks.append(check_run(at_l, what + " --explain under last-valid", helper + ["--explain"], lambda rc, o, e:
                                    rc == 0 and o == want and f" · file · mirror absent at {at}; " in e))
        _n, population, findings = arm_mirror_landed(repo, kit)
        named = any(k == AGENTS_KEY for k, _w in findings)
        ok = named if name in ("mirror-stale-refuse", "mirror-shim-exit-one") else not findings
        checks.append((at_l, "arm_mirror_landed", ok, f"{len(findings)} finding(s) · "
                       + ("; ".join(f"{k}: {w}" for k, w in findings) or population)))
    finally:
        for made in scratch:
            remove_repo(made)
    asserted, wrong = print_checks(name, checks)
    if name == "mirror-landed-merge" and not wrong:
        print(f"policy-fixture: {name} · fresh at the rewrite")
    return asserted, wrong


def run_mirror_absent_adopter(name):
    """`mirror-absent-adopter` (TOOL-dGroundRules-21 S15): an adopter with no mirror, over a target
    whose HEAD carries neither the policy file nor a mirror, the policy file scaffolded in its working
    tree, and over a target with no commit at all. `arm_mirror_parity` and `arm_on_invalid` must each
    print `not graded` and no finding over both."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        carried = t / "carried"
        build_reader_repo(carried, None)
        write_policy(carried, policy.render_scaffold(policy.load_catalogue(KIT), None))
        (t / "bare").mkdir()
        run_fixture_git(t / "bare", "init", "-q")
        for target, repo in (("HEAD carries neither", carried), ("no commit", t / "bare")):
            for arm in ("arm_mirror_parity", "arm_on_invalid"):
                verdict, findings = run_arm(ARM[arm], repo, KIT)
                checks.append((target, arm, verdict.startswith("not graded · ") and not findings,
                               f"{verdict} · {findings or 'no finding'}"))
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def run_mirror_landed_parity(name):
    """The shim's `landed` against the reader's `derive_landed_revision` in six ladder states, each
    remote's main a different commit: two remotes with GOV_REMOTE naming the second; two without;
    one remote; no remote; no remote, on master; one remote with no remote HEAD, on master. The same
    sha in each, or both refusing with the same whole line (TOOL-dGroundRules-73, TOOL-dGroundRules-80).
    The shim runs under the bash `resolve_bash` finds able to see it, whatever PATH puts first, and
    the case names it."""
    repo, kit, bare = build_landed_repo(policy.load_catalogue(KIT))
    checks = []
    try:
        bash = resolve_bash((kit / "policy-shim.sh").as_posix())
        if bash is None:
            print(f"policy-fixture: {name} · WRONG: no bash can see the shim: GOV_BASH, Git's own "
                  "bin/bash.exe and each bash on PATH were each tried; set GOV_BASH")
            return 1, 1
        print(f"policy-fixture: {name} · the shim runs under {bash}")
        run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
        run_fixture_git(repo, "remote", "add", FIXTURE_SECOND, repo.as_posix())
        run_fixture_git(repo, "update-ref", f"refs/remotes/{FIXTURE_SECOND}/main", "HEAD~1")
        for state, drop, gov in (("two remotes, GOV_REMOTE", None, FIXTURE_SECOND), ("two remotes", None, None),
                                 ("one remote", FIXTURE_SECOND, None), ("no remote", FIXTURE_REMOTE, None),
                                 ("no remote, on master", None, None),
                                 ("one remote, no remote HEAD, on master", None, None)):
            if drop:
                run_fixture_git(repo, "remote", "remove", drop)
            if state == "no remote, on master":
                run_fixture_git(repo, "branch", "-m", "main", "master")
            if state == "one remote, no remote HEAD, on master":
                run_fixture_git(repo, "remote", "add", FIXTURE_REMOTE, bare.as_posix())
                run_fixture_git(repo, "update-ref", f"refs/remotes/{FIXTURE_REMOTE}/master", "HEAD")
            if gov:
                os.environ["GOV_REMOTE"] = gov
            try:
                want, why, line = policy.derive_landed_revision(repo)[0], "", ""
            except policy.Refusal as exc:
                want, why, line = None, exc.why, str(exc)
            finally:
                os.environ.pop("GOV_REMOTE", None)
            checks.append(check_run(
                state, f"policy-shim.sh landed against derive_landed_revision ({want[:8] if want else 'refused: ' + why})",
                [bash, (kit / "policy-shim.sh").as_posix(), "landed"],
                lambda rc, o, e, want=want, line=line: rc == 0 and o.strip() == want if want else rc == 2 and not o and e.strip() == line,
                cwd=repo, env={**os.environ, **({"GOV_REMOTE": gov} if gov else {})}))
    finally:
        remove_repo(repo)
        remove_repo(bare)
    return print_checks(name, checks)


def run_mirror_upgrade(name):
    """`mirror-upgrade` (KICK-dKeptSession-50 S1, S2): a pre-unit mirror, the render at HEAD with the
    store's key taken out of `legacy_blobs`, committed in `build_landed_repo`'s repository, read by
    this kit's own adopter with `--target`, each path forward-slashed. First the skipped upgrade, as an
    update with `GOVKIT_RERENDER=0` exported leaves the mirror unrendered: `adopt-policy.sh --check`
    must print `arm_mirror_parity` with 1 finding naming `legacy_blobs`. Its exit is 1 whatever the
    mirror holds, since `arm_legacy_homes` finds gov's list against the scratch tree, so the line is
    what is read. Then the `[[regenerate]]` row's argv, `adopt-policy.sh --scaffold`, must exit 0
    printing `kept` and `policy: mirror written`, the written mirror's `legacy_blobs` naming the
    store, and `policy.py mirror --check` there must print `policy: mirror fresh`."""
    repo, kit, bare = build_landed_repo(policy.load_catalogue(KIT))
    adopter = (KIT / "adopt-policy.sh").as_posix()
    checks = []
    try:
        bash = resolve_bash(adopter)
        if bash is None:
            return print_checks(name, [(name, "a bash that can see the adopter", False, "none: set GOV_BASH")])
        store = policy.derive_kit_rel(presets.STORE)
        doc = json.loads(policy.render_mirror(repo, "HEAD"))
        del doc["legacy_blobs"][store]
        Path(repo, *MIRROR_FILE).write_bytes(
            (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii"))
        run_fixture_git(repo, "add", "--", policy.MIRROR_REL)
        run_fixture_git(repo, "commit", "-q", "-m", "a pre-unit mirror, the store's key omitted")
        # The arm's own line and its first finding line, never the other arms' findings over the scratch tree.
        wants, said = ("policy-check: arm_mirror_parity · 1 finding(s) · ", "  legacy_blobs: differs from the render at HEAD"), []
        scenario, what, ok, seen = check_run(
            "the pre-unit mirror kept", "adopt-policy.sh --check", [bash, adopter, "--check", "--target", repo.as_posix()],
            lambda rc, o, e: not said.extend(next((ln for ln in o.split("\n") if ln.startswith(w)), "(no line)")
                                             for w in wants) and rc == 1 and "(no line)" not in said)
        checks.append((scenario, what, ok, seen.split(" · stdout ")[0] + " · " + " · ".join(s.strip() for s in said)))
        checks.append(check_run("the pre-unit mirror", "adopt-policy.sh --scaffold", [bash, adopter, "--scaffold",
                                "--target", repo.as_posix()], lambda rc, o, e: rc == 0 and o.startswith("kept ")
                                and any(ln.startswith("policy: mirror written") for ln in o.split("\n"))))
        recorded = sorted(json.loads(Path(repo, *MIRROR_FILE).read_bytes()).get("legacy_blobs") or {})
        checks.append(("the written mirror", f"legacy_blobs names {store}", store in recorded,
                       "legacy_blobs " + (", ".join(recorded) or "(none)")))
        checks.append(check_get("the written mirror", repo, ["--check"], lambda rc, o, e: rc == 0
                                and o == "policy: mirror fresh\n", kit=KIT, verb="mirror"))
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    finally:
        remove_repo(repo)
        remove_repo(bare)
    return print_checks(name, checks)


# Each JS list is found by its DECLARATION, a line opening `const`, `let` or `var` (KICK-dKeptSession-63
# S8), so a header comment spelling a list is neither counted nor graded; the brackets span newlines.
MIRROR_KIT_INPUTS_RX = re.compile(r"^(?:const|let|var)\s+MIRROR_KIT_INPUTS\s*=\s*(\[[^\]]*\])", re.M)
MIRROR_LEGACY_INPUTS_RX = re.compile(r"^(?:const|let|var)\s+MIRROR_LEGACY_INPUTS\s*=\s*(\[[^\]]*\])", re.M)
# A name no input of the kit carries, which the comment plant's declaration adds.
MIRROR_PLANTED_NAME = "planted-input.toml"


def read_mirror_literal(text, const, rx):
    """`(names, seen)`: the one `<const> = [...]` declaration `rx` takes from policy-mirror.js's
    `text`, parsed as JSON, or `(None, <why>)` where it is absent, doubled, unparseable or no list of
    names (KICK-dKeptSession-63 S26: each list must have exactly one declaration)."""
    found = rx.findall(text)
    if len(found) != 1:
        return None, f"policy-mirror.js holds {len(found)} {const} declaration(s), not one"
    try:
        names = json.loads(found[0])
    except ValueError as exc:  # a JSONDecodeError is a ValueError
        return None, f"policy-mirror.js's {const} did not read: {type(exc).__name__}: {exc}"
    if not isinstance(names, list) or not all(isinstance(n, str) for n in names):
        return None, f"policy-mirror.js's {const} literal is no list of names: {found[0]}"
    return names, ""


def check_mirror_inputs(text):
    """`(ok, seen)` for policy-mirror.js's `text` (KICK-dKeptSession-63 S21): its two lists, each read
    by its one declaration, held to `policy.derive_mirror_inputs()` in ONE join,
    `{derive_kit_rel(n) for n in MIRROR_KIT_INPUTS} | set(MIRROR_LEGACY_INPUTS)`, so a legacy name is
    never spelled by the kit's prefix. A declaration absent, doubled, unparseable or no list of names,
    or a name `derive_kit_rel` refuses, is not ok; unequal sets name each input on one side only."""
    kit, why_kit = read_mirror_literal(text, "MIRROR_KIT_INPUTS", MIRROR_KIT_INPUTS_RX)
    legacy, why_legacy = read_mirror_literal(text, "MIRROR_LEGACY_INPUTS", MIRROR_LEGACY_INPUTS_RX)
    if kit is None or legacy is None:
        return False, "; ".join(w for w in (why_kit, why_legacy) if w)
    try:
        js = {policy.derive_kit_rel(n) for n in kit} | set(legacy)
        want = set(policy.derive_mirror_inputs())
    except policy.Refusal as exc:
        return False, f"derive_kit_rel refused: {exc}"
    only = [f"{r} in derive_mirror_inputs alone" for r in sorted(want - js)]
    only += [f"{r} in the JS lists alone" for r in sorted(js - want)]
    return not only, "; ".join(only) or f"{len(js)} input(s) on each side: {', '.join(sorted(js)) or '(none)'}"


def derive_mirror_plants(text):
    """`(label, planted text, what its seen must name)` per plant of `mirror-input-parity`'s own arm
    (KICK-dKeptSession-63 AC8, AC21, AC26), each staged on `text`: a header comment spelling
    `MIRROR_KIT_INPUTS` as the list stood while the declaration gains MIRROR_PLANTED_NAME, a second
    `MIRROR_KIT_INPUTS` declaration, and `MIRROR_LEGACY_INPUTS` declared nowhere. A plant whose
    declaration is absent from `text` stages nothing and is returned as `text` itself."""
    kit = MIRROR_KIT_INPUTS_RX.search(text)
    legacy = MIRROR_LEGACY_INPUTS_RX.search(text)
    plants = []
    try:
        names = json.loads(kit[1]) if kit else None
    except ValueError:
        names = None
    if isinstance(names, list):
        grown = json.dumps([*names, MIRROR_PLANTED_NAME])
        commented = (f"// MIRROR_KIT_INPUTS = {json.dumps(names)};\n" + text[:kit.start(1)] + grown + text[kit.end(1):])
        plants.append(("a header comment spelling the list while the declaration holds a second name",
                       commented, MIRROR_PLANTED_NAME))
    else:
        plants.append(("a header comment spelling the list while the declaration holds a second name", text,
                       MIRROR_PLANTED_NAME))
    plants.append(("MIRROR_KIT_INPUTS declared twice",
                   text + (f"\n{kit[0]};\n" if kit else ""), "2 MIRROR_KIT_INPUTS declaration(s)"))
    plants.append(("MIRROR_LEGACY_INPUTS declared nowhere",
                   (text[:legacy.start()] + text[legacy.end():]) if legacy else text,
                   "0 MIRROR_LEGACY_INPUTS declaration(s)"))
    return plants


def run_mirror_input_parity(name):
    """`mirror-input-parity` (KICK-dKeptSession-59 S1, KICK-dKeptSession-62 S24): this kit's
    policy-mirror.js, its `MIRROR_KIT_INPUTS` and `MIRROR_LEGACY_INPUTS` each read by its one
    declaration (KICK-dKeptSession-63 S8, S26) and held together to `policy.derive_mirror_inputs()`
    read live from the kit's own policy.py, by `check_mirror_inputs`' one join (S21). Beside it the
    case's own arm: each of `derive_mirror_plants`' texts, staged on the file as read, reds naming
    what it planted, so a reader grading a comment's literal, a second declaration or an absent one
    is a WRONG here and never a pass."""
    try:
        text = (KIT / "policy-mirror.js").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return print_checks(name, [("the JS literals", "policy-mirror.js read", False,
                                    f"policy-mirror.js did not read: {type(exc).__name__}: {exc}")])
    ok, seen = check_mirror_inputs(text)
    checks = [("the kit's two lists", "MIRROR_KIT_INPUTS by derive_kit_rel and MIRROR_LEGACY_INPUTS against "
               "derive_mirror_inputs", ok, seen)]
    for label, planted, needle in derive_mirror_plants(text):
        pok, pseen = check_mirror_inputs(planted)
        staged = planted != text
        checks.append(("a planted policy-mirror.js", label, staged and not pok and needle in pseen,
                       pseen if staged else "the plant did not stage: its declaration is absent"))
    return print_checks(name, checks)


# ---- the minimal guard (TOOL-dGroundRules-6) ----------------------------------------------------

GUARD_FILES = ("guard.py", "guarded-paths.txt", *READER_FILES)  # the reader: the mirror shape's `mirror --print`
GUARD_MIRROR = ("guard-mirror-render", "guard-mirror-beside-catalogue", "guard-mirror-branch-green")
GUARD_INPUTS = ("guard-mirror-beside-conf", "guard-mirror-inputs-join")  # TOOL-dGroundRules-25 S19, S21
GUARD_RUN = ("guard-run-live", "guard-run-terminal", "guard-run-other-branch")  # PLAY-dOrderedCharter-84
GUARD_RUN_POLICY = ("guard-run-policy", "guard-run-policy-open", "guard-run-policy-merge",  # TOOL-dBoundRoles-95
                    "guard-run-policy-reader")  # TOOL-dBoundRoles-96
# TOOL-dBoundRoles-6 S2: the rendered-paths shape over the role index the list names, judged against a
# stub renderer the guard finds where `resolve_kit_dir` probes, beside the kit copy; its exit is a file.
GUARD_RENDER = ("guard-render-admitted", "guard-render-drift", "guard-render-unstaged", "guard-render-deleted",
                "guard-render-no-kit", "guard-render-beside")
RENDER_STUB = ('import pathlib, sys\nrc = int((pathlib.Path(__file__).parent / "rc").read_text())\n'
               'print("render_agents: 0 agent type(s) and 1 index graded")\n'
               'if rc:\n    print("render_agents: drift .claude/roles.json")\nsys.exit(rc)\n')
DEPLOY_REL = ".governance/deploy.toml"
DECISIONS_REL = "memory/DECISIONS.md"
# A measured-file cap whose key carries slashes and a leading dot, and the spec folder's class row, so
# the guard's key handling is proved on the shapes the census holds, not on one-segment names
# (TOOL-dGroundRules-21 S22).
BIG_FILE = ".claude/skills/x/SKILL.md"
# The [runtime] table leads the file: guard-not-budgets raises its count, which sits outside budgets.*,
# and a row appended at the end, as guard-new-row's is, still lands under [budgets] (TOOL-dGroundRules-77).
GUARD_POLICY = f'[runtime]\nagents-in-flight = 4\n\n[budgets]\n"{BIG_FILE}" = 100\n"small.md" = 50\n"memory/builds/*/spec/" = 10\n'
BIG, SMALL, CLASS = f'"{BIG_FILE}" = 100\n', '"small.md" = 50\n', '"memory/builds/*/spec/" = 10\n'
FLIGHT = "agents-in-flight = 4\n"
# A census row for each GUARD_POLICY cap the shipped census lacks, in the shape its measured-file rows take:
# a policy file setting a cap with no row does not validate, so the mirror renders the last valid revision
# and never this file (TOOL-dSteadyHold-9).
GUARD_CAPS = "".join(f'\n[[cap]]\nname = "{cap}"\nclass = "switch"\nunit = "bytes"\nenforcer = "{{prefix}}/check-template-size.sh"\n'
                     f'home = "limits:{cap}"\nfamily = false\nresearch = 0\nships = false\n' for cap in (BIG_FILE, "small.md"))
RAISED = (POLICY_REL, lambda t: t.replace(BIG, '# RAISED 100 -> 120, 2026-10-23, TOOL-xFix-1, measured 118 bytes\n'
                                                 f'"{BIG_FILE}" = 120\n'))
UNARGUED = (POLICY_REL, lambda t: t.replace(BIG, f'"{BIG_FILE}" = 120\n'))
ROW = (DECISIONS_REL, lambda t: t + f"- TOOL-xFix-1 · {BIG_FILE} raised to 120\n")
NO_RAISED, NO_ROW = "no RAISED", f"no {DECISIONS_REL} row"
# case -> [(scenario, [(path, edit of its text, "" when absent)], the exit wanted, needles stdout
# must carry, needles it must not)]; each scenario is staged alone over a fresh commit.
GUARD_PLANTS = {
    "guard-admits-raise": [("raise", [RAISED, ROW], 0, [f"policy-guard: admitted · budgets.\"{BIG_FILE}\" 100 -> 120"], [])],
    "guard-lowered": [("lowered", [(POLICY_REL, lambda t: t.replace(BIG, f'# RAISED 100 -> 90\n"{BIG_FILE}" = 90\n')), ROW],
                       1, ["a lowering"], [])],
    "guard-two-raised": [("two raised", [RAISED, (POLICY_REL, lambda t: t.replace(SMALL, '# RAISED 50 -> 60\n'
                                                                                   '"small.md" = 60\n')), ROW],
                          1, ["2 keys changed"], [])],
    "guard-class-row": [("class row", [(POLICY_REL, lambda t: t.replace(
        CLASS, '# RAISED 10 -> 20\n"memory/builds/*/spec/" = 20\n')), ROW], 1, ["not a measured-file cap"], [])],
    "guard-beside-change": [("beside a change", [RAISED, (POLICY_REL, lambda t: t.replace(
        "[budgets]\n", '[budgets]\nenforce = "refuse"\n')), ROW], 1, ["2 keys changed"], [])],
    "guard-beside-path": [("beside a path", [RAISED, ROW, (DEPLOY_REL, lambda t: t + 'planted = "a line"\n')],
                           1, [f"refused · {DEPLOY_REL} · "], [])],
    "guard-no-record": [("no record", [UNARGUED], 1, [NO_RAISED, NO_ROW], [])],
    "guard-no-argument": [("no argument", [UNARGUED, ROW], 1, [NO_RAISED], [NO_ROW])],
    "guard-no-row": [("no row", [RAISED], 1, [NO_ROW], [NO_RAISED])],
    "guard-other-paths": [
        ("mirror", [(policy.MIRROR_REL, lambda t: t + "\n")], 1,
         [f"refused · {policy.MIRROR_REL} · differs from its render at HEAD",
          f"git restore --staged --worktree {policy.MIRROR_REL}"], []),
        ("instructions", [(".governance/instructions.toml", lambda t: 'planted = "a manifest"\n')], 1,
         ["refused · .governance/instructions.toml · "], []),
        ("deploy", [(DEPLOY_REL, lambda t: t.replace("fixture", "planted"))], 1, [f"refused · {DEPLOY_REL} · "], []),
    ],
    "guard-new-row": [("new row", [(POLICY_REL, lambda t: t + '# RAISED 0 -> 10\n"new.md" = 10\n'), ROW],
                       1, ['a key was added: budgets."new.md"'], [])],
    "guard-removed-row": [("removed row", [(POLICY_REL, lambda t: t.replace(SMALL, "")), ROW],
                           1, ["a key was removed"], [])],
    "guard-other-line": [("another line", [RAISED, ROW, (POLICY_REL, lambda t: t.replace(CLASS, CLASS + "# planted\n"))],
                          1, ["another line of the policy file changed"], [])],
    "guard-not-budgets": [("not budgets", [(POLICY_REL, lambda t: t.replace(FLIGHT, "# RAISED 4 -> 6\nagents-in-flight = 6\n")), ROW],
                           1, ["only a cap under budgets.*"], [])],
    "guard-not-a-count": [("not a count", [(POLICY_REL, lambda t: t.replace(SMALL, '"small.md" = "60"\n')), ROW],
                           1, ["is not a count"], [])],
}


def build_guard_repo():
    """build_repo's fixture with guard.py and its list copied beside the catalogue, a tracked BIG_FILE
    and small.md, a deploy.toml, a decision log holding one row, and a policy file whose [budgets]
    table sets BIG_FILE to 100, "small.md" to 50 and the class row "memory/builds/*/spec/" to 10,
    behind a runtime table setting agents-in-flight to 4, and GUARD_CAPS appended to the kit copy's
    census, all committed. -> (repo, kit copy)."""
    repo, kit = build_repo(policy.load_catalogue(KIT))
    for f in GUARD_FILES:
        (kit / f).write_bytes((KIT / f).read_bytes().replace(b"\r\n", b"\n"))
    write_edit(kit / budgets.CENSUS, lambda t: t + GUARD_CAPS)
    for rel, text in ((BIG_FILE, "big\n"), ("small.md", "small\n"), (DEPLOY_REL, 'deployer = "fixture"\n'),
                      (DECISIONS_REL, "# decisions\n\n- TOOL-xFix-0 · the first row\n"), (POLICY_REL, GUARD_POLICY)):
        Path(repo, rel).parent.mkdir(parents=True, exist_ok=True)
        Path(repo, rel).write_text(text, encoding="utf-8", newline="\n")
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "the guard and its subjects")
    return repo, kit


def run_guard_case(name):
    """`guard.py --staged` over build_guard_repo, judged by its exit code and stdout: each scenario of
    GUARD_PLANTS staged alone, or for `guard-merge-side` a merge of a branch whose policy file differs,
    conflicted, concluded with the branch's side (exit 0, a parent's blob) and then with a third text
    (exit 1). The GUARD_MIRROR cases (TOOL-dGroundRules-19) commit a catalogue row and run
    `mirror --write`, whose render must hold GUARD_POLICY's own cap: `guard-mirror-render` stages the
    mirror alone, exit 0; `guard-mirror-beside-catalogue` first moves the row back into the index, exit 1;
    `guard-mirror-branch-green` does it on a branch, commits the admitted mirror, and runs
    `mirror --check` at the new HEAD, which must be fresh, or over an empty index records its own WRONG
    and commits nothing. The GUARD_RUN cases (PLAY-dOrderedCharter-84)
    commit a driver declaring `PHASES_TERMINAL` on a branch `run/t`, then per scenario a run-state
    record, its own commit or detach, and the staged deploy and instructions edits."""
    repo, kit = build_guard_repo()
    guard = [sys.executable, str(kit / "guard.py"), "--staged"]
    checks = []
    try:
        if name == "guard-merge-side":
            for branch, n in (("side", 60), ("main", 55)):
                run_fixture_git(repo, "checkout", "-q", *(["-b"] if branch == "side" else []), branch)
                write_policy(repo, GUARD_POLICY.replace(SMALL, f'"small.md" = {n}\n'))
                run_fixture_git(repo, "commit", "-q", "-am", branch)
            try:
                run_fixture_git(repo, "merge", "-q", "side")
            except subprocess.CalledProcessError:
                pass  # the conflict is the point; MERGE_HEAD says whether it happened
            merging = bool((policy.run_git(repo, "rev-parse", "-q", "--verify", "MERGE_HEAD") or "").strip())
            checks.append(("merge", "a conflicted merge of side is in progress", merging,
                           "MERGE_HEAD " + ("resolves" if merging else "does not resolve")))
            run_fixture_git(repo, "checkout", "--theirs", "--", POLICY_REL)
            run_fixture_git(repo, "add", "--", POLICY_REL)
            checks.append(check_run("merge, the branch's side", "guard.py --staged", guard,
                                    lambda rc, o, e: rc == 0, cwd=repo))
            write_policy(repo, GUARD_POLICY.replace(SMALL, '"small.md" = 70\n'))
            run_fixture_git(repo, "add", "--", POLICY_REL)
            checks.append(check_run("merge, a third text", "guard.py --staged", guard,
                                    lambda rc, o, e: rc == 1 and "policy-guard: refused" in o, cwd=repo))
        if name in GUARD_MIRROR:
            beside = name == "guard-mirror-beside-catalogue"
            if name == "guard-mirror-branch-green":
                run_fixture_git(repo, "checkout", "-q", "-b", "side")
            write_edit(kit / policy.CATALOGUE, lambda t: t + render_planted_row("a catalogue row an agent adds"))
            run_fixture_git(repo, "add", "--", str(kit / policy.CATALOGUE))
            run_fixture_git(repo, "commit", "-q", "-m", "a catalogue row")
            checks.append(check_get("the row committed", repo, ["--write"], lambda rc, o, e: rc == 0
                                    and o.startswith("policy: mirror written"), kit=kit, verb="mirror"))
            # The write exits 0 over an invalid policy file too, rendering the last valid one, the scaffold.
            cap = policy.render_dotted(("budgets", BIG_FILE))
            held = json.loads(Path(repo, *MIRROR_FILE).read_bytes())["keys"].get(cap, {}).get("value")
            checks.append(("the render", f"holds {cap} at the policy file's 100", held == 100, f"value {held}"))
            if beside:  # the row back in the index beside the mirror rendered over it
                run_fixture_git(repo, "reset", "-q", "--soft", "HEAD~1")
            run_fixture_git(repo, "add", "--", policy.MIRROR_REL)
            want, needle = (1, f"its input {budgets.derive_kit_rel()}{policy.CATALOGUE} is staged changed") if beside \
                else (0, "equals its render at HEAD")
            checks.append(check_run("the mirror staged" + (" beside the row" if beside else " alone"), "guard.py --staged",
                                    guard, lambda rc, o, e: rc == want and needle in o, cwd=repo))
            if name == "guard-mirror-branch-green":
                # `--quiet` exits 1 on a staged change, which run_git answers with None. An empty index is this
                # case's own WRONG, never a commit that raises and takes every later case with it.
                staged = policy.run_git(repo, "diff", "--cached", "--quiet") is None
                checks.append(("the mirror to commit", "git diff --cached --quiet", staged,
                               "a staged change" if staged else "the index is empty, so nothing was committed"))
                if staged:
                    run_fixture_git(repo, "commit", "-q", "-m", "the mirror, regenerated")
                    checks.append(check_get("the mirror committed", repo, ["--check"], lambda rc, o, e: rc == 0
                                            and o == "policy: mirror fresh\n", kit=kit, verb="mirror"))
        if name in GUARD_INPUTS:
            # TOOL-dGroundRules-25 S19, S21: an input the mirror records, staged changed beside a mirror
            # rendered at HEAD. `-beside-conf` stages `.agent-cap.conf`, an input no guarded path names;
            # `-inputs-join` first commits a render recording one input more than today's, so the guard
            # reads its inputs from the mirror's own record, never from a list of its own.
            extra = policy.LEGACY_FANOUT
            if name == "guard-mirror-inputs-join":
                extra = ".zz-recorded.conf"
                write_edit(kit / "policy.py", lambda t: t.replace("LEGACY_INPUTS = (LEGACY_FANOUT, OVERLAY_REL)",
                                                                  f"LEGACY_INPUTS = (LEGACY_FANOUT, OVERLAY_REL, {extra!r})"))
                run_fixture_git(repo, "add", "-A")
                run_fixture_git(repo, "commit", "-q", "-m", "a render recording one more input")
            checks.append(check_get("HEAD", repo, ["--write"], lambda rc, o, e: rc == 0
                                    and o.startswith("policy: mirror written"), kit=kit, verb="mirror"))
            recorded = json.loads(Path(repo, *MIRROR_FILE).read_bytes()).get("legacy_blobs", {})
            checks.append(("the render", f"records {extra} under legacy_blobs", extra in recorded, f"legacy_blobs {sorted(recorded)}"))
            Path(repo, extra).write_text("FANOUT_CAP=2\n", encoding="utf-8", newline="\n")
            run_fixture_git(repo, "add", "--", extra, policy.MIRROR_REL)
            checks.append(check_run(f"the mirror staged beside {extra}", "guard.py --staged", guard, lambda rc, o, e:
                                    rc == 1 and f"its input {extra} is staged changed" in o, cwd=repo))
        if name in GUARD_RUN:
            # Literals only, so the case reads no source file: the driver's terminal set, then per
            # scenario (phase, run-branch, the step after the record's commit, exit, stdout needles).
            run_rel, driver_rel = "memory/builds/tRun/RUN.md", "vendor/gov/run/unattended.sh"
            admitted = (f"policy-guard: admitted · {DEPLOY_REL} .governance/instructions.toml · "
                        f"the run-branch of {run_rel}, phase BUILDING")
            unnamed = "no run-state file at HEAD names run/t as its run-branch"
            live = ("BUILDING", "refs/heads/run/t")
            scenarios = {
                "guard-run-live": [("live", live, None, 0, [admitted]),
                                   ("run-branch with no refs/heads/", ("BUILDING", "run/t"), None, 0, [admitted])],
                "guard-run-terminal": [
                    ("landed", ("LANDED", live[1]), None, 1,
                     [f"refused · {DEPLOY_REL}", "its phase at HEAD, LANDED, is terminal"]),
                    ("aborted", ("ABORTED", live[1]), None, 1, ["its phase at HEAD, ABORTED, is terminal"]),
                    ("the driver removed", live, "driver", 1, ["no unattended driver at HEAD declares PHASES_TERMINAL"])],
                "guard-run-other-branch": [
                    ("another branch named", ("BUILDING", "refs/heads/run/other"), None, 1, [unnamed]),
                    ("the record only staged", live, "staged", 1, [unnamed]),
                    ("detached", live, "detach", 1, ["HEAD is detached"])],
            }[name]
            run_fixture_git(repo, "checkout", "-q", "-b", "run/t")
            Path(repo, driver_rel).parent.mkdir(parents=True, exist_ok=True)
            Path(repo, driver_rel).write_text('PHASES_TERMINAL="LANDED ABORTED"\n', encoding="utf-8", newline="\n")
            run_fixture_git(repo, "add", "--", driver_rel)
            run_fixture_git(repo, "commit", "-q", "-m", "the driver")
            base = run_fixture_git(repo, "rev-parse", "HEAD")
            for scenario, facts, step, want, present in scenarios:
                for i, record in enumerate([facts] + ([live] if step == "staged" else [])):
                    if i:  # the HEAD record removed in a commit, then a live one staged and never committed
                        run_fixture_git(repo, "rm", "-q", "--", run_rel)
                        run_fixture_git(repo, "commit", "-q", "-m", "the run-state record removed")
                    Path(repo, run_rel).parent.mkdir(parents=True, exist_ok=True)
                    Path(repo, run_rel).write_text("## Run facts\nphase: {}\nrun-branch: {}\n".format(*record),
                                                   encoding="utf-8", newline="\n")
                    run_fixture_git(repo, "add", "--", run_rel)
                    if not i:
                        run_fixture_git(repo, "commit", "-q", "-m", "the run-state record")
                if step == "driver":
                    run_fixture_git(repo, "rm", "-q", "--", driver_rel)
                    run_fixture_git(repo, "commit", "-q", "-m", "the driver removed")
                if step == "detach":
                    run_fixture_git(repo, "checkout", "-q", "--detach")
                for rel, edit in GUARD_PLANTS["guard-other-paths"][1][1] + GUARD_PLANTS["guard-other-paths"][2][1]:
                    path = Path(repo, rel)
                    path.write_text(edit(path.read_text(encoding="utf-8") if path.exists() else ""),
                                    encoding="utf-8", newline="\n")
                    run_fixture_git(repo, "add", "--", rel)
                checks.append(check_run(scenario, "guard.py --staged", guard, lambda rc, o, e, want=want, present=present:
                                        rc == want and all(n in o for n in present), cwd=repo))
                run_fixture_git(repo, "reset", "-q", "--hard")
                run_fixture_git(repo, "checkout", "-q", "run/t")
                run_fixture_git(repo, "reset", "-q", "--hard", base)
        if name in GUARD_RENDER:
            # TOOL-dBoundRoles-6 S2: a role index committed under the list's render line, then one staged
            # change of it per case. The renderer is a stub beside the kit copy, where the guard's
            # `resolve_kit_dir` probes, exiting as its `rc` file says; `-no-kit` writes none.
            import guard as mguard
            index = mguard.RENDER_INDEX
            write_fixture = lambda rel, text: Path(repo, rel).write_text(text, encoding="utf-8", newline="\n")  # noqa: E731
            Path(repo, index).parent.mkdir(parents=True, exist_ok=True)
            write_fixture(index, '{"roles": {}}\n')
            run_fixture_git(repo, "add", "--", index)
            run_fixture_git(repo, "commit", "-q", "-m", "a role index")
            if name != "guard-render-no-kit":
                stub = kit.parent / mguard.RENDERER[0]
                stub.mkdir(parents=True, exist_ok=True)
                (stub / mguard.RENDERER[1]).write_text(RENDER_STUB, encoding="utf-8", newline="\n")
                (stub / "rc").write_text("1" if name == "guard-render-drift" else "0", encoding="utf-8")
            if name == "guard-render-deleted":
                run_fixture_git(repo, "rm", "-q", "--", index)
            else:
                write_fixture(index, '{"roles": {"r": {}}}\n')
                run_fixture_git(repo, "add", "--", index)
            if name == "guard-render-unstaged":
                write_fixture(index, '{"roles": {"r": {"agent": true}}}\n')
            if name == "guard-render-beside":
                write_fixture(DEPLOY_REL, 'deployer = "planted"\n')
                run_fixture_git(repo, "add", "--", DEPLOY_REL)
            want, needle = {
                "guard-render-admitted": (0, f"policy-guard: admitted · {index} · each equals its render"),
                "guard-render-drift": (1, f"refused · {index} · render_agents.py --check exited 1: render_agents: drift {index}"),
                "guard-render-unstaged": (1, f"refused · {index} · the staged bytes are not its working-tree bytes"),
                "guard-render-deleted": (1, f"refused · {index} · deleted or retyped"),
                "guard-render-no-kit": (1, f"refused · {index} · no roles kit to re-render it"),
                "guard-render-beside": (1, f"refused · {index} · an agent's commit may change {POLICY_REL} alone"),
            }[name]
            checks.append(check_run(name[len("guard-render-"):], "guard.py --staged", guard,
                                    lambda rc, o, e: rc == want and needle in o, cwd=repo))
        for scenario, edits, want, present, absent in GUARD_PLANTS.get(name, []):
            for rel, edit in edits:
                path = Path(repo, rel)
                path.write_text(edit(path.read_text(encoding="utf-8") if path.exists() else ""),
                                encoding="utf-8", newline="\n")
                run_fixture_git(repo, "add", "--", rel)
            checks.append(check_run(scenario, "guard.py --staged", guard, lambda rc, o, e, want=want, present=present,
                                    absent=absent: rc == want and all(n in o for n in present)
                                    and not any(n in o for n in absent), cwd=repo))
            run_fixture_git(repo, "reset", "-q", "--hard")
    finally:
        remove_repo(repo)
    return print_checks(name, checks)


def run_guard_run_policy(name):
    """The GUARD_RUN_POLICY cases (TOOL-dBoundRoles-95): `guard.py --staged` over build_guard_repo on the live
    run's branch `run/t`, the tracking ref at a landed policy file that sets no `policy-file.guard`, each
    scenario over a reset of both. `guard-run-policy` stages a change of the policy file in each shape, then
    after a commit of the run moving the key, the catalogue's default, the cap census or a catalogue row the
    landed file sets, and with no landed revision, exit 1 each; `guard-run-policy-open` lands each value that opens the file, exit 0, then the argued raise under
    `owner-only`, exit 0 by its own line; `guard-run-policy-merge` concludes a conflicted merge with the
    branch's side, exit 0, then with a third text, exit 1; `guard-run-policy-reader` (TOOL-dBoundRoles-96)
    overwrites the kit copy's `policy.py` with a stub printing each output that is no answer, exit 1 each, then
    reads the key under an interpreter that does not start. Each moved default, census and row is read back
    through `policy.py get` first, so the plant is seen to move what the reader prints."""
    repo, kit = build_guard_repo()
    env = {**os.environ, "GOV_REMOTE": "", "GOV_DEFAULT_BRANCH": ""}
    guard = [sys.executable, str(kit / "guard.py"), "--staged"]
    tracking, run_rel = f"refs/remotes/{FIXTURE_REMOTE}/main", "memory/builds/tRun/RUN.md"
    driver_rel = "vendor/gov/run/unattended.sh"
    opened = '\n[policy-file]\nguard = "{}"\n'
    admitted = f"policy-guard: admitted · {POLICY_REL} · the run-branch of {run_rel}, phase BUILDING"
    leaves = f"leaves {POLICY_REL} to the owner, who commits it from a terminal"
    held = f"policy-guard: no run admits it · {run_rel}, phase BUILDING, names this branch, and policy-file.guard "
    # A landed file that sets no cap, so no census row decides whether `validate` passes it.
    valid, unset = f"[runtime]\n{FLIGHT}", f"(not set in {POLICY_REL} at "
    closed = [f"refused · {POLICY_REL} · ", f"{held}= owner-only {leaves}", "committed from a terminal."]
    checks = []

    def write_record(branch):
        Path(repo, run_rel).parent.mkdir(parents=True, exist_ok=True)
        Path(repo, run_rel).write_text(f"## Run facts\nphase: BUILDING\nrun-branch: {branch}\n", encoding="utf-8", newline="\n")
        run_fixture_git(repo, "add", "--", run_rel)
        run_fixture_git(repo, "commit", "-q", "-m", f"the run-state record names {branch}")

    def write_landed(text):
        run_fixture_git(repo, "checkout", "-q", "--detach", tracking)
        write_policy(repo, text)
        run_fixture_git(repo, "commit", "-q", "-am", "a landed policy file")
        run_fixture_git(repo, "update-ref", tracking, "HEAD")
        run_fixture_git(repo, "checkout", "-q", "run/t")

    def write_staged(text=GUARD_POLICY.replace(FLIGHT, "agents-in-flight = 6\n")):
        write_policy(repo, text)
        run_fixture_git(repo, "add", "--", POLICY_REL)

    def write_commit(text=None):
        if text is not None:
            write_policy(repo, text)
        run_fixture_git(repo, "commit", "-q", "-am", "the run's own commit")

    def write_moved_default():
        write_edit(kit / policy.CATALOGUE, lambda t: t.replace('"agents-within-mandate"]\ndefault = "owner-only"',
                                                               '"agents-within-mandate"]\ndefault = "agents-within-mandate"'))
        write_commit()

    def add_get(scenario, value, source=None):
        args = ["policy-file.guard", *(["--json"] if source else [])]
        checks.append(check_get(f"{scenario}, the reader", repo, args, lambda rc, o, e: rc == 0 and (
            (json.loads(o)["value"], json.loads(o)["source"]) == (value, source) if source else o == f"{value}\n"),
            env=env, kit=kit))

    def add_judged(scenario, want, needles):
        checks.append(check_run(scenario, "guard.py --staged", guard, lambda rc, o, e: rc == want
                                and all(n in o for n in needles), cwd=repo, env=env))

    def run_reset():
        run_fixture_git(repo, "reset", "-q", "--hard", base)
        run_fixture_git(repo, "clean", "-qfd", "--", POLICY_FILE[0])
        run_fixture_git(repo, "update-ref", tracking, landed)

    try:
        run_fixture_git(repo, "checkout", "-q", "-b", "run/t")
        write_landed(valid)
        landed = run_fixture_git(repo, "rev-parse", tracking)
        Path(repo, driver_rel).parent.mkdir(parents=True, exist_ok=True)
        Path(repo, driver_rel).write_text('PHASES_TERMINAL="LANDED ABORTED"\n', encoding="utf-8", newline="\n")
        run_fixture_git(repo, "add", "--", driver_rel)
        write_record("refs/heads/run/t")
        base = run_fixture_git(repo, "rev-parse", "HEAD")
        if name == "guard-run-policy":
            write_staged()
            add_judged("the policy file alone", 1, [*closed, unset])
            run_reset()
            write_record("run/t")
            write_staged()
            add_judged("run-branch with no refs/heads/", 1, closed)
            run_reset()
            write_staged()
            Path(repo, DEPLOY_REL).write_text('deployer = "planted"\n', encoding="utf-8", newline="\n")
            run_fixture_git(repo, "add", "--", DEPLOY_REL)
            add_judged("beside the answers", 1, [*closed, f"refused · {DEPLOY_REL} · ", f"apart from {POLICY_REL}"])
            run_reset()
            run_fixture_git(repo, "rm", "-q", "--", POLICY_REL)
            add_judged("deleted", 1, closed)
            run_reset()
            blob = run_fixture_git(repo, "rev-parse", f"HEAD:{POLICY_REL}")
            run_fixture_git(repo, "update-index", "--cacheinfo", f"120000,{blob},{POLICY_REL}")
            add_judged("retyped", 1, closed)
            run_reset()
            run_fixture_git(repo, "mv", POLICY_REL, f"{POLICY_FILE[0]}/moved.toml")
            add_judged("renamed away", 1, closed)
            run_reset()
            run_fixture_git(repo, "rm", "-q", "--", POLICY_REL)
            write_commit()
            write_staged()
            add_judged("added", 1, [*closed, "added, not a cap raised"])
            for value in ("agents-with-reason", "agents-within-mandate"):
                run_reset()
                write_staged(valid + opened.format(value))
                add_judged(f"{value} in the same commit", 1, closed)
                run_reset()
                write_commit(valid + opened.format(value))
                write_staged(valid.replace("= 4", "= 6") + opened.format(value))
                add_judged(f"{value} after a commit of the run", 1, closed)
            run_reset()
            write_moved_default()
            add_get("the default moved", "agents-within-mandate")
            write_staged()
            add_judged("the default moved", 1, [*closed, unset])
            run_reset()
            write_landed(valid + opened.format("nobody"))
            write_moved_default()
            add_get("the default moved, the landed file invalid", "agents-within-mandate")
            write_staged()
            add_judged("the default moved, the landed file invalid", 1, [*closed, "is invalid"])
            # TOOL-dBoundRoles-96: a landed owner-only over an older opened revision, made invalid by the run's own
            # edit of a file that decides validity, so the reader falls back to the opened one.
            cap = next(c.name for c in budgets.read_cap_census(repo).values() if not c.family)
            for what, newest, rel, edit, why in (
                    ("the census moved", f"\n[budgets]\n{json.dumps(cap)} = 100\n", budgets.CENSUS,
                     lambda t: "[[cap]]\n".join(r for r in t.split("[[cap]]\n") if f'name = "{cap}"\n' not in r),
                     "names no row of the cap census"),
                    ("the catalogue row moved", "\n[review]\nmax-rounds = 4\n", policy.CATALOGUE,
                     lambda t: t.replace('name = "review.max-rounds"\n', 'name = "review.max-planted"\n'), "is invalid")):
                run_reset()
                write_landed(valid + opened.format("agents-within-mandate"))
                write_landed(valid + opened.format("owner-only") + newest)
                add_get(f"before {what}", "owner-only", "file")
                write_edit(kit / rel, edit)
                write_commit()
                add_get(what, "agents-within-mandate", "last-valid")
                write_staged()
                add_judged(what, 1, [*closed, "is invalid", why])
            run_reset()
            run_fixture_git(repo, "update-ref", "-d", tracking)
            write_staged()
            add_judged("no landed revision", 1, [f"refused · {POLICY_REL} · ", f"{held}does not read, so it {leaves}", tracking])
        if name == "guard-run-policy-open":
            for value in ("agents-with-reason", "agents-within-mandate"):
                write_landed(valid + opened.format(value))
                write_staged()
                add_judged(value, 0, [admitted])
                run_reset()
            for rel, edit in (RAISED, ROW):
                write_edit(Path(repo, rel), edit)
                run_fixture_git(repo, "add", "--", rel)
            add_judged("the argued raise", 0, [f'policy-guard: admitted · budgets."{BIG_FILE}" 100 -> 120'])
        if name == "guard-run-policy-merge":
            run_fixture_git(repo, "checkout", "-q", "-b", "side")
            write_commit(GUARD_POLICY.replace(SMALL, '"small.md" = 60\n'))
            run_fixture_git(repo, "checkout", "-q", "run/t")
            write_commit(GUARD_POLICY.replace(SMALL, '"small.md" = 55\n'))
            try:
                run_fixture_git(repo, "merge", "-q", "side")
            except subprocess.CalledProcessError:
                pass  # the conflict is the point; MERGE_HEAD says whether it happened
            merging = bool((policy.run_git(repo, "rev-parse", "-q", "--verify", "MERGE_HEAD") or "").strip())
            checks.append(("merge", "a conflicted merge of side is in progress", merging,
                           "MERGE_HEAD " + ("resolves" if merging else "does not resolve")))
            run_fixture_git(repo, "checkout", "--theirs", "--", POLICY_REL)
            run_fixture_git(repo, "add", "--", POLICY_REL)
            add_judged("merge, the branch's side", 0, [])
            write_staged(GUARD_POLICY.replace(SMALL, '"small.md" = 70\n'))
            add_judged("merge, a third text", 1, closed)
        if name == "guard-run-policy-reader":
            answer = {"value": "agents-within-mandate", "source": "file", "reason": "planted"}
            for said in ("no json", "[]", "{}", *(json.dumps({**answer, **wrong}) for wrong in (
                    {"value": [answer["value"]]}, {"source": 1}, {"reason": 1}))):
                (kit / "policy.py").write_text(f"print({said!r})\n", encoding="utf-8", newline="\n")
                write_staged()
                add_judged(f"the reader prints {said}", 1, [f"refused · {POLICY_REL} · ",
                                                            f"{held}does not read, so it {leaves}"])
                run_reset()
            spec = importlib.util.spec_from_file_location("planted_guard", kit / "guard.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            try:
                with unittest.mock.patch.object(sys, "executable", str(kit / "no-such-python")):
                    answered = module.read_guard_value("policy-file.guard")
            except OSError as exc:
                answered = exc, "uncaught"
            checks.append(("the reader does not start", "read_guard_value", answered[0] is None
                           and answered[1].startswith("policy.py did not start: "), repr(answered)))
    finally:
        remove_repo(repo)
    return print_checks(name, checks)


# ---- the legacy policy homes (TOOL-dGroundRules-7) ----------------------------------------------

LEGACY_CONF = 'GATE_BOUND="3"\nKEPT_KEY="1"\n'
LEGACY_GATE = "#!/usr/bin/env sh\n# The fixture's gate file.\n#   GOV_PYTHON=<launcher>  a documented key\nINHERITED_RED_MAX_AGE=10\n"
LEGACY_HOUSE = '[effort]\ndefault = "medium"\n\n[gates]\n'
LEGACY_REPORT = "  legacy homes: "
LEGACY_CASES = ("today", "planted-row", "growth", "widened", "shrink", "retrofit", "unmarked", "absent-homes",
                "withheld", "drain-merge")
LEGACY_WIDEN = "widened:TOOL-bPlanted-1"  # the `widened` case's disposition, the widen route's row
TREE_KIT = "memory-tree"  # the sibling kit the legacy-homes fixture copies the factory from and into
LEGACY_FACTORY = ("legacy_ledger.py", "coverage_join.py", "backlog.py")  # the memory-tree copy and its two imports


def build_legacy_repo(t, gate, house, also=()):
    """A repository at `t`/r holding a copy of this kit's policy.py, catalogue and summary list at the
    kit's own path; gov's own govkit registry under the copy's tool root, found as
    `derive_registry_tree` finds it from gov's top, so the copy's census answers `source` and its
    `legacy-homes` registration is gov's, never retyped; the memory-tree kit's LEGACY_FACTORY files,
    from the kit `resolve_kit_dir` finds, in the `memory-tree` directory the copy's probe reads; an
    empty `memory/project/`; a `.unattended.conf`, the gate file's text `gate` (none where None) and,
    where `house`, a house file where the copy resolves HOUSE_HOME. Committed on main and pushed to one
    bare remote, then the copy's `legacy_ledger.py seed --population legacy-homes` runs the
    registration's seed argv against the kit copy and writes the list, committed and pushed, so the
    landed list is that seed (TOOL-dWitnessedBar-20 §4 "The fixture"); each population `also` names,
    gov's registration again, is seeded alike in that commit (KICK-dKeptSession-69 S6). -> the kit copy."""
    repo = t / "r"
    kit = repo / (policy.run_git(KIT, "rev-parse", "--show-prefix") or "").strip()  # derived, never spelled
    kit.mkdir(parents=True)
    for f in (*READER_FILES, policy.CATALOGUE, policy.LIST):
        (kit / f).write_bytes((KIT / f).read_bytes().replace(b"\r\n", b"\n"))
    top = derive_source_top()
    _tree, troot = policy.derive_registry_tree(top)
    if troot is None:
        raise RuntimeError(f"no {policy.REGISTRY_REL} in gov's tree, so the fixture has no registration to copy")
    lib = resolve_kit_dir(TREE_KIT, LEGACY_FACTORY[0], KIT)
    copies = {kit.parent / policy.REGISTRY_REL: Path(top, troot, policy.REGISTRY_REL)}
    copies.update({kit.parent / TREE_KIT / f: lib / f for f in LEGACY_FACTORY})
    for dest, src in copies.items():
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(src.read_bytes().replace(b"\r\n", b"\n"))
    homes = {repo / ".unattended.conf": LEGACY_CONF}
    if gate is not None:
        homes[Path(repo, policy.GATE_FILE)] = gate
    if house:
        homes[kit.parent / policy.HOUSE_HOME[len(policy.TOOL_ROOT):]] = LEGACY_HOUSE  # where resolve_kit_dir probes
    for path, text in homes.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    (repo / "memory" / "project").mkdir(parents=True)
    run_fixture_git(t, "init", "-q", "--bare", "b.git")
    run_fixture_git(repo, "init", "-q")
    run_fixture_git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    run_fixture_git(repo, "remote", "add", FIXTURE_REMOTE, (t / "b.git").as_posix())
    for msg in ("the legacy homes", "the legacy list, seeded"):
        for population in (policy.LEGACY_POPULATION, *also) if msg.endswith("seeded") else ():
            # `lists --write` never creates a list: the factory's seed does
            rc, out = run_case_argv(repo, [sys.executable, str(kit.parent / TREE_KIT / LEGACY_FACTORY[0]),
                                           "seed", "--population", population])
            if rc != 0 or not out.startswith(f"armed {population} "):
                raise RuntimeError(f"the seed exited {rc}: {out.strip()}")
        run_fixture_git(repo, "add", "-A")
        run_fixture_git(repo, "commit", "-q", "-m", msg)
        run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
    return kit


def derive_legacy_home(repo):
    """The `legacy-homes` registration's home in the fixture repository `repo`, read from its own copy
    of the registry, so this module spells no path for the list -> the absolute path."""
    _ll, reg = policy.read_legacy_registration(repo)
    return Path(repo, reg.home)


def render_legacy_row(conf, key, sha, disposition="seeded"):
    """One ledger row of the list: the key's fields, the count 1, the sha and the disposition, TAB-separated."""
    return "\t".join((conf, key, "1", sha, disposition)) + "\n"


def run_legacy_lists(kit, verb):
    """The kit copy's `policy.py lists <verb>`, run in its repository -> (exit code, stdout and stderr)."""
    p = subprocess.run([sys.executable, str(kit / "policy.py"), "lists", verb], cwd=kit, capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    return p.returncode, (p.stdout + p.stderr).replace("\r", "")


def check_legacy_lists(case, kit, verb, want_rc, want_reports, label=None):
    """The kit copy's `lists <verb>` judged by its exit code and its exact `legacy homes` reports ->
    ((scenario, what, ok, what it observed), its output)."""
    rc, out = run_legacy_lists(kit, verb)
    reports = [ln[len(LEGACY_REPORT):] for ln in out.split("\n") if ln.startswith(LEGACY_REPORT)]
    ok = rc == want_rc and reports == want_reports
    seen = f"exit {rc} · {len(reports)} report(s)" + "".join(f" · {r}" for r in reports)
    return (label or f"case {case}: {'green' if rc == 0 else 'red' if rc == 1 else 'refused'}", f"lists {verb}", ok,
            seen + ("" if ok else f" · output {out.strip()!r}")), out


def check_legacy_drain_merge(kit, repo, listed):
    """`drain-merge` (TOOL-dWitnessedBar-20 S8, AC9): the row-keyed driver gov wires, `merge-rows.py`,
    configured as `merge.rows.driver` with the list's `merge=rows` attribute in the repository's own
    attributes file; branch `x` drains the gate key INHERITED_RED_MAX_AGE and branch `y` the conf key
    GATE_BOUND, two adjacent rows of the list, each by `lists --write`; `y` merged into `x` must exit 0
    with no conflict marker and both rows gone, every other row as seeded, and `lists --check` green
    after it. -> [checks]."""
    case = "drain-merge"
    mt = resolve_kit_dir("memory-tree", "merge-rows.py", KIT)
    run_fixture_git(repo, "config", "merge.rows.driver",
                    f'"{Path(sys.executable).as_posix()}" "{(mt / "merge-rows.py").as_posix()}" %O %A %B %P')
    rel = listed.relative_to(repo).as_posix()
    Path(repo, ".git", "info").mkdir(parents=True, exist_ok=True)
    Path(repo, ".git", "info", "attributes").write_text(f"{rel} merge=rows\n", encoding="utf-8", newline="\n")
    before = listed.read_text(encoding="utf-8").split("\n")
    for branch, path, line in (("x", Path(repo, policy.GATE_FILE), "INHERITED_RED_MAX_AGE=10\n"),
                               ("y", repo / ".unattended.conf", 'GATE_BOUND="3"\n')):
        run_fixture_git(repo, "checkout", "-q", "-b", branch, "main")
        write_edit(path, lambda s, line=line: s.replace(line, ""))
        run_legacy_lists(kit, "--write")
        run_fixture_git(repo, "commit", "-q", "-am", f"{branch} drains a key and its row")
    run_fixture_git(repo, "checkout", "-q", "x")
    try:
        run_fixture_git(repo, "merge", "-q", "--no-edit", "y")
        said = "merged"
    except subprocess.CalledProcessError as exc:
        said = f"merge exited {exc.returncode}: {(exc.stdout or '').strip()} {(exc.stderr or '').strip()}".strip()
    after = listed.read_text(encoding="utf-8")
    drained = {f"{policy.GATE_FILE}\tINHERITED_RED_MAX_AGE\t", ".unattended.conf\tGATE_BOUND\t"}
    want = "\n".join(ln for ln in before if not any(ln.startswith(d) for d in drained))
    ok = said == "merged" and "<<<<<<<" not in after and after == want
    checks = [(f"case {case}: {'green' if ok else 'red'}", "two drains merged by the row driver", ok,
               f"{said} · {'both rows gone, every other row as seeded' if after == want else 'the list ' + repr(after)}")]
    checks.append(check_legacy_lists(case, kit, "--check", 0, [], label=f"case {case}, after the merge: green")[0])
    return checks


def run_legacy_homes(name):
    """The legacy-homes list over a planted repository per case, each judged by the copy's `lists`
    verbs: `today` green unplanted; `planted-row` a row typed for a key no home holds, red naming it as
    an unmeasured row no scan finds and as a row the base lacks; `growth` a conf key added and its row
    typed `seeded`, red with the new-home report alone, and `lists --write` exiting 1 with the list
    unchanged; `widened` the same row typed `widened:<record>`, the widen route's row, green; `shrink` a
    conf key removed, red with the unmeasured-row report alone, then green after `lists --write` with
    that row gone and every other line byte-equal; `retrofit` a cutoff and a pin added, green with no
    row for either; `unmarked` a gate key GATE_ENV_MARKS lacks in the landed list, red with the no-mark
    report, and `lists --marks legacy-homes` printing it `unmarked`; `absent-homes` no gate file and no
    house file, green with one announce line for each; `withheld` the list deleted at its home, the
    shape of every tree but gov's, green with the not-graded line and no report (TOOL-dGroundRules-76);
    `drain-merge` two branches draining adjacent rows, merged by the row driver
    (`check_legacy_drain_merge`)."""
    checks = []
    for case in LEGACY_CASES:
        t = Path(tempfile.mkdtemp(prefix="pol-"))
        try:
            gate = None if case == "absent-homes" else LEGACY_GATE + ("GATE_PLANTED=1\n" if case == "unmarked" else "")
            kit = build_legacy_repo(t, gate, case != "absent-homes")
            repo = t / "r"
            conf, listed = repo / ".unattended.conf", derive_legacy_home(repo)
            sha = run_fixture_git(repo, "rev-parse", "HEAD")
            if case == "planted-row":
                write_edit(listed, lambda s: s + render_legacy_row(".unattended.conf", "PLANTED_KEY", sha))
                checks.append(check_legacy_lists(case, kit, "--check", 1, [
                    "unmeasured row .unattended.conf PLANTED_KEY: no scan of the legacy homes finds it, re-run lists --write",
                    "gained .unattended.conf PLANTED_KEY: a row the list at the base lacks"])[0])
            elif case in ("growth", "widened"):
                write_edit(conf, lambda s: s + 'PLANTED_NEW="1"\n')
                disposition = "seeded" if case == "growth" else LEGACY_WIDEN
                write_edit(listed, lambda s: s + render_legacy_row(".unattended.conf", "PLANTED_NEW", sha, disposition))
                new = [f".unattended.conf PLANTED_NEW is a new legacy home and the list is shrink-only; carry it as a key "
                       f"in {policy.derive_catalogue_rel()} instead"] if case == "growth" else []
                checks.append(check_legacy_lists(case, kit, "--check", 1 if new else 0, new)[0])
                if case == "growth":
                    held = listed.read_bytes()
                    check = check_legacy_lists(case, kit, "--write", 1, new, label=f"case {case}: lists --write")[0]
                    same = listed.read_bytes() == held
                    checks.append(check[:2] + (check[2] and same, check[3] + f" · the list {'unchanged' if same else 'CHANGED'}"))
            elif case == "shrink":
                write_edit(conf, lambda s: s.replace('KEPT_KEY="1"\n', ""))
                checks.append(check_legacy_lists(case, kit, "--check", 1, [
                    "unmeasured row .unattended.conf KEPT_KEY: no scan of the legacy homes finds it, re-run lists --write"])[0])
                before = listed.read_bytes().split(b"\n")
                checks.append(check_legacy_lists(case, kit, "--write", 0, [], label=f"case {case}: lists --write")[0])
                after = listed.read_bytes().split(b"\n")
                kept = [ln for ln in before if not ln.startswith(b".unattended.conf\tKEPT_KEY\t")]
                exact = after == kept and len(before) == len(after) + 1
                check = check_legacy_lists(case, kit, "--check", 0, [], label=f"case {case}, after lists --write: green")[0]
                checks.append(check[:2] + (check[2] and exact, check[3] + (
                    " · the row gone, every other line byte-equal" if exact else f" · the list {b'|'.join(after)!r}")))
            elif case == "retrofit":
                write_edit(conf, lambda s: s + 'PLANTED_CUTOFF="2026-11-01"\nPLANTED_PIN="3"\n')
                checks.append(check_legacy_lists(case, kit, "--check", 0, [])[0])
                check = check_legacy_lists(case, kit, "--write", 0, [], label=f"case {case}: lists --write")[0]
                rows = [r for r in listed.read_text(encoding="utf-8").split("\n") if "\tPLANTED_" in r]
                checks.append(check[:2] + (check[2] and not rows, check[3] + f" · {len(rows)} PLANTED_ row(s) listed"))
            elif case == "withheld":
                listed.unlink()  # the shape of every tree but gov's, whose home holds the list
                check, out = check_legacy_lists(case, kit, "--check", 0, [])
                told = f"policy lists: {policy.LEGACY_LIST} · not graded · {policy.LEGACY_WITHHELD}" in out.split("\n")
                checks.append(check[:2] + (check[2] and told, check[3] + f" · {'announced not graded' if told else 'NO not-graded line'}"))
            elif case == "drain-merge":
                checks += check_legacy_drain_merge(kit, repo, listed)
            else:
                check, out = check_legacy_lists(case, kit, "--check", 1 if case == "unmarked" else 0,
                                                [f"GATE_PLANTED in {policy.GATE_FILE} has no mark in GATE_ENV_MARKS"]
                                                if case == "unmarked" else [])
                if case == "absent-homes":
                    told = [h for h in (policy.GATE_FILE, policy.HOUSE_HOME)
                            if sum(ln.startswith(f"legacy homes: no {h} ") for ln in out.split("\n")) == 1]
                    check = check[:2] + (check[2] and len(told) == 2, check[3] + f" · announced: {', '.join(told) or 'none'}")
                checks.append(check)
                if case == "unmarked":
                    rc, out = run_case_argv(kit, [sys.executable, str(kit / "policy.py"), "lists", "--marks",
                                                  policy.LEGACY_POPULATION])
                    row = f"{policy.GATE_FILE}\tGATE_PLANTED\tunmarked"
                    checks.append((f"case {case}: lists --marks", f"exit 0 and the row {row!r}",
                                   rc == 0 and row in out.split("\n"), f"exit {rc} · {out.strip()!r}"))
        except (subprocess.CalledProcessError, RuntimeError, OSError, policy.Refusal) as exc:
            checks.append((f"case {case}: not built", "the fixture", False,
                           f"{type(exc).__name__}: {(getattr(exc, 'stderr', '') or '').strip() or exc}"))
        finally:
            remove_repo(t)
    return print_checks(name, checks)


def run_legacy_main_dropped(name):
    """`legacy-homes-main-dropped` (TOOL-dGroundRules-21 S24): a branch opened from main and committed
    once, then main drops the conf key KEPT_KEY with its row and lands; the branch's merge-base still
    holds the row and the branch's derivation still carries the key. The branch's `lists --check` must
    report no `new legacy home`, and exit 0: the base is the merge-base, never the landed tip."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        kit = build_legacy_repo(t, LEGACY_GATE, True)
        repo, conf = t / "r", t / "r" / ".unattended.conf"
        run_fixture_git(repo, "checkout", "-q", "-b", "b")
        Path(repo, "branch-work.md").write_text("the branch's own change\n", encoding="utf-8", newline="\n")
        run_fixture_git(repo, "add", "-A")
        run_fixture_git(repo, "commit", "-q", "-m", "the branch, opened before main dropped a key")
        run_fixture_git(repo, "checkout", "-q", "main")
        write_edit(conf, lambda s: s.replace('KEPT_KEY="1"\n', ""))
        run_legacy_lists(kit, "--write")
        run_fixture_git(repo, "commit", "-q", "-am", "main drops KEPT_KEY and its row")
        run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
        run_fixture_git(repo, "checkout", "-q", "b")
        check, out = check_legacy_lists("main-dropped", kit, "--check", 0, [], label="the branch after main dropped KEPT_KEY")
        grew = "is a new legacy home" in out
        checks.append(check[:2] + (check[2] and not grew, check[3] + f" · {'a NEW LEGACY HOME reported' if grew else 'no new legacy home'}"))
    except (subprocess.CalledProcessError, RuntimeError, OSError) as exc:
        checks.append((name, "the fixture", False, f"{type(exc).__name__}: {(getattr(exc, 'stderr', '') or '').strip() or exc}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def run_legacy_present(name):
    """`legacy-homes-present` (TOOL-dGroundRules-17, re-pointed by TOOL-dWitnessedBar-20 S8): gov's own
    govkit registry, found as `derive_registry_tree` finds it, holds one `[[ledger]]` table whose
    `population` is `legacy-homes` and whose `home` is a file, and this kit's directory holds no
    `legacy-homes.txt`. Where the list is absent `arm_legacy_homes` announces itself not graded, so on
    gov's tree this case is what reds a list deleted or unregistered there; the leg running it is gov's
    alone. It reads that registry with tomllib, never `read_registrations`, so the guard trace sees no
    read of the descriptors it does not guard. Its `kit.toml` withholds UNSCANNED_LIST from installs by a
    `project-owned` rule naming it, keyed on the reader's constant (TOOL-dLandedOwners-4 S3)."""
    top = derive_source_top()
    try:
        _tree, troot = policy.derive_registry_tree(top)
        tables = [] if troot is None else tomllib.loads(
            Path(top, troot, policy.REGISTRY_REL).read_text(encoding="utf-8")).get("ledger", [])
        named = [r for r in tables if isinstance(r, dict) and r.get("population") == policy.LEGACY_POPULATION]
        seen = f"{len(named)} [[ledger]] table(s) name {policy.LEGACY_POPULATION}"
    except (OSError, tomllib.TOMLDecodeError, policy.Refusal) as exc:
        named, seen = [], f"the registry does not read: {exc}"
    home = named[0].get("home") if len(named) == 1 else None
    held = isinstance(home, str) and Path(top, home).is_file()
    stray = (KIT / policy.LEGACY_LIST).exists()
    try:
        withheld, wseen = derive_withheld_names(KIT), "no such rule"
    except (OSError, tomllib.TOMLDecodeError) as exc:
        withheld, wseen = [], f"kit.toml does not read: {exc}"
    return print_checks(name, [
        ("the registration", f"gov's govkit registry registers {policy.LEGACY_POPULATION} once, its home a file", held,
         seen + (f" · home {home} {'present' if held else 'ABSENT'}" if home is not None else "")),
        ("the kit", f"no {policy.LEGACY_LIST} in this kit's directory", not stray,
         f"{'a STRAY list' if stray else 'none'} in {KIT.as_posix()}"),
        ("the descriptor", f"a project-owned kit.toml rule naming {UNSCANNED_LIST}", UNSCANNED_LIST in withheld,
         "withheld from installs" if UNSCANNED_LIST in withheld else wseen)])


def run_settings_stage(name):
    """`settings-after-charter` (TOOL-aLighterUnit-4): this kit's `[[generated]]` row for `.claude/settings.json`
    names a later `stage` than the playbook kit's `[[regenerate]]` row that writes `AGENTS.md`, whose commit
    trailer it renders; the items of one stage run at once. A descriptor that does not read, or that holds
    not exactly one such row with a stage, is a WRONG. It does not check that a landing honours the stages."""
    target, charter = "/".join(SETTINGS_FILE), "AGENTS.md"
    try:
        own = tomllib.loads((KIT / "kit.toml").read_text(encoding="utf-8")).get("generated", [])
        book = tomllib.loads((resolve_kit_dir("playbook", "render_playbook.py", KIT) / "kit.toml")
                             .read_text(encoding="utf-8")).get("regenerate", [])
    except (OSError, LookupError, tomllib.TOMLDecodeError) as exc:
        return print_checks(name, [(name, "the two descriptors", False, f"{type(exc).__name__}: {exc}")])
    after = [r.get("stage") for r in own if r.get("path") == target]
    before = [r.get("stage") for r in book if charter in r.get("writes", [])]
    held = len(after) == len(before) == 1 and all(isinstance(s, int) for s in after + before) and after[0] > before[0]
    return print_checks(name, [("the stages", f"{target} renders after {charter}", held,
                                f"{target} at stage {after}, {charter} at stage {before}")])


# ---- reader coverage (TOOL-dGroundRules-8) -----------------------------------------------------

RC_KEY, RC_OWNER = "fixture.planted", "bPlanted"
RC_SPEC = "memory/builds/bPlanted/spec/2026-10-23-spec-TOOL-bPlanted-1.md"
RC_HEADER = "# TOOL-bPlanted-1 — a planted spec\n\n**Status:** {} · rev-1 · 2026-10-23 · node d · Tier-1 · base 0123abcd\n"
RC_CALL = 'value = resolve("fixture.planted")\n'
RC_CLI = "python policy.py get fixture.planted\n"
# case -> (catalogue rows (key, owner), the planted spec's token at the landed revision, its token in
# the working tree, the tracked files planted {path: text}, the key that must red or None, the count
# of keys graded). `not-a-reader` also carries this module, copied to the kit copy's path.
RC_CASES = {
    "landed-no-reader": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED", {}, RC_KEY, 1),
    "unlanded": ([(RC_KEY, RC_OWNER)], "OPEN", "OPEN", {}, None, 0),
    "no-build": ([(RC_KEY, "bAbsent")], "CLOSED", "CLOSED", {}, None, 0),
    "reader-python": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED", {"consumer.py": RC_CALL}, None, 1),
    "reader-cli": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED", {"consumer.sh": RC_CLI}, None, 1),
    "reader-shim": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                    {"consumer.sh": 'value=$(bash "$kit/policy-shim.sh" get fixture.planted)\n'}, None, 1),
    "reader-js": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                  {"consumer.js": "const value = mirror.get('fixture.planted');\n"}, None, 1),
    "not-a-reader": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                     {"notes.md": RC_CALL, "consumer.test.sh": RC_CLI, "consumer.py": "# " + RC_CALL,
                      policy.MIRROR_REL: json.dumps({"keys": {RC_KEY: {"value": "a"}}}) + "\n"},
                     RC_KEY, 1),
    "history-not-tree": ([(RC_KEY, RC_OWNER)], "CLOSED", "OPEN", {}, RC_KEY, 1),
    "tree-not-history": ([(RC_KEY, RC_OWNER)], "OPEN", "CLOSED", {}, None, 0),
    "pattern-read": ([("fixture.*", RC_OWNER)], "CLOSED", "CLOSED",
                     {"consumer.sh": 'python policy.py get "fixture.$name"\n'}, None, 1),
    "pattern-only-sibling": ([("fixture.*", RC_OWNER), ("fixture.exact", RC_OWNER)], "CLOSED", "CLOSED",
                             {"consumer.sh": "python policy.py get fixture.exact\n"}, "fixture.*", 2),
    # a module constant passed by name to a nested call, and three shapes that must not read it: the
    # name only in a message tuple, a name bound in another file (TOOL-dLandedOwners-2), and the name
    # passed to a method opened after a quote and `.`, "%s".format(KEY) (TOOL-aDeferredReader-3 S1)
    "reader-constant": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                        {"consumer.py": 'KEY = "fixture.planted"\n\n\ndef read_value(root):\n'
                                        "    value = read(root, resolve(root, KEY))\n    return value\n"}, None, 1),
    "constant-unread": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                        {"consumer.py": 'KEY = "fixture.planted"\nprint("%s" % (KEY,))\nmsg = "%s".format(KEY)\n',
                         "other.py": "value = resolve(KEY)\n"},
                        RC_KEY, 1),
    # a key passed by a JavaScript const after `).`, the same const ending in `;` and a `//` comment, a
    # Python local, a local with an `r` prefix and a `#` comment, a local joined with a name, and a
    # `for` over a tuple whose second literal is the key (TOOL-aDeferredReader-3 S5)
    "reader-js-constant": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                           {"consumer.js": "const KEY = 'fixture.planted'\n\nfunction readValue (root) {\n"
                                           "  return require(helper).readPolicy(KEY, { repo: root }).value\n}\n"},
                           None, 1),
    "reader-js-constant-commented": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                                     {"consumer.js": "const KEY = 'fixture.planted'; // the key\n\n"
                                                     "function readValue (root) {\n"
                                                     "  return require(helper).readPolicy(KEY, { repo: root }).value\n}\n"},
                                     None, 1),
    "reader-local": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                     {"consumer.py": 'def read_value():\n    key = "fixture.planted"\n    return resolve(key)\n'},
                     None, 1),
    "reader-local-prefixed": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                              {"consumer.py": 'def read_value():\n    key = r"fixture.planted"  # the key\n'
                                              "    return resolve(key)\n"},
                              None, 1),
    "reader-local-joined": ([("fixture.<name>", RC_OWNER)], "CLOSED", "CLOSED",
                            {"consumer.py": 'def read_value(name):\n    key = "fixture." + name\n    return resolve(key)\n'},
                            None, 1),
    "reader-for-tuple": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                         {"consumer.py": 'def read_value(slot):\n    for key in (f"fixture.{slot}", "fixture.planted"):\n'
                                         "        value = resolve(key)\n        if value is not None:\n"
                                         "            return value\n"},
                         None, 1),
    # the CLI's get in an argv list by a module constant, and a list whose name no constant binds
    "reader-argv": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                    {"consumer.py": 'KEY = "fixture.planted"\n\n\ndef read_value(policy):\n'
                                    '    return run([PY, str(policy), "get", KEY])\n'}, None, 1),
    "argv-unbound": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                     {"consumer.py": 'def read_value(policy, key):\n    return run([PY, str(policy), "get", key])\n',
                      "other.py": 'KEY = "fixture.planted"\n'}, RC_KEY, 1),
    # the argv list with the key a literal
    "reader-argv-literal": ([(RC_KEY, RC_OWNER)], "CLOSED", "CLOSED",
                            {"consumer.py": 'got = run_kit_verb("policy", "policy.py", ["get", "fixture.planted"], repo)\n'},
                            None, 1),
    # a key built by a `%s` template (DEPL-dShippedRelease-170), its last part passed by a caller and through a second one:
    # both of those keys read, and the third, whose last part only a message names, does not
    "reader-template": ([("fixture.<name>.one", RC_OWNER), ("fixture.<name>.two", RC_OWNER), ("fixture.<name>.three", RC_OWNER)],
                        "CLOSED", "CLOSED",
                        {"consumer.py": "def read_fact(name, fact, root):\n"
                                        '    return resolve("fixture.%s.%s" % (name, fact), root)\n\n\n'
                                        "def read_other(name, fact, root):\n    return read_fact(name, fact, root)\n\n\n"
                                        'def read_all(name, root):\n    print("no reader of", "three")\n'
                                        '    return read_fact(name, "one", root), read_other(name, fact="two", root=root)\n'},
                        "fixture.<name>.three", 3),
}


def read_import_state():
    """-> an ExitStack whose close() puts sys.modules and sys.path back as they stand now:
    every entry evicted or rebound restored, every module first imported since dropped. Each
    runner that builds a kit copy takes it once per sub-case, so the modules a sub-case imports
    from its copy never outlive it (TOOL-aDeferredReader-2 S1)."""
    held = contextlib.ExitStack()
    held.enter_context(unittest.mock.patch.dict(sys.modules))
    held.enter_context(unittest.mock.patch.object(sys, "path", list(sys.path)))
    return held


def build_reader_coverage_repo(t, name, spec=None, prefix=None, tree_lib=True):
    """The case's repository at `t`/r on main: the kit copy at this kit's own path, or at `prefix`,
    holding a catalogue of the case's rows (`spec`, else RC_CASES[name]), the planted spec with its
    landed token, and the planted files, committed and pushed to one bare remote, so the landed
    revision is that commit; then the spec's working-tree token written over it, and, where `tree_lib`,
    the memory-tree kit's `tree_lib.py` untracked beside the kit copy, where `resolve_kit_dir` finds
    it from there (TOOL-dGroundRules-21 S26). -> the kit copy."""
    rows, at_landing, in_tree, plants, _red, _n = spec or RC_CASES[name]
    repo = t / "r"
    own = (policy.run_git(KIT, "rev-parse", "--show-prefix") or "").strip()  # derived, never spelled
    kit = repo / (prefix or own)
    files = {**plants, RC_SPEC: RC_HEADER.format(at_landing)}
    if name == "not-a-reader":  # this module names the key in reader shapes, as its fixtures do
        files[(kit / Path(__file__).name).relative_to(repo).as_posix()] = Path(__file__).read_text(encoding="utf-8")
    files[(kit / policy.CATALOGUE).relative_to(repo).as_posix()] = "".join(
        f'[[key]]\nname = "{k}"\nallowed = ["a"]\ndefault = "a"\nowner = "{o}"\n\n' for k, o in rows)
    for rel, text in files.items():
        Path(repo, rel).parent.mkdir(parents=True, exist_ok=True)
        Path(repo, rel).write_text(text, encoding="utf-8", newline="\n")
    run_fixture_git(t, "init", "-q", "--bare", "b.git")
    run_fixture_git(repo, "init", "-q")
    run_fixture_git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    run_fixture_git(repo, "remote", "add", FIXTURE_REMOTE, (t / "b.git").as_posix())
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "the landed state")
    run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
    Path(repo, RC_SPEC).write_text(RC_HEADER.format(in_tree), encoding="utf-8", newline="\n")
    if tree_lib:  # design_lib beside it, which `read_key_carriers` loads for a red case (TOOL-aDeferredReader-1)
        lib = Path(load_tree_lib().__file__)
        (kit.parent / lib.parent.name).mkdir(parents=True, exist_ok=True)
        for module in (lib.name, "design_lib.py"):
            shutil.copyfile(lib.parent / module, kit.parent / lib.parent.name / module)
    return kit


def run_reader_coverage(name):
    """`check_reader_coverage` over one repository per RC_CASES case, printing `case <name>: red|green`:
    a red case must find exactly one key with no reader, its key and owner named; a green case none;
    each must grade its count of keys, and a case grading none must print the announce line. Each
    case runs inside `read_import_state`'s hold, closed first in its `finally`, so the `design_lib`
    a red case imports from the kit copy is dropped with it (TOOL-aDeferredReader-2 S1)."""
    checks = []
    for case, (_rows, _at, _in, _plants, red, want_n) in RC_CASES.items():
        t = Path(tempfile.mkdtemp(prefix="pol-"))
        held = read_import_state()
        try:
            kit = build_reader_coverage_repo(t, case)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                n, findings = check_reader_coverage(t / "r", kit=kit)
            told = "so this arm checked nothing at" in out.getvalue()
            ok = n == want_n and (told or n) and (
                len(findings) == 1 and f": {red} (owner {RC_OWNER}, landed at " in findings[0] if red else not findings)
            checks.append((f"case {case}: {'red' if findings else 'green'}", "check_reader_coverage", bool(ok),
                           f"graded {n} · " + ("; ".join(findings) or out.getvalue().strip().replace("\n", " · "))))
        except subprocess.CalledProcessError as exc:
            checks.append((f"case {case}: not built", "the fixture's git", False,
                           f"git exited {exc.returncode}: {(exc.stderr or '').strip() or '(no stderr)'}"))
        except policy.Refusal as exc:
            checks.append((f"case {case}: refused", "check_reader_coverage", False, str(exc)))
        finally:
            held.close()
            remove_repo(t)
    return print_checks(name, checks)


RELOCATED_PREFIX = "vendor/gov/policy/"  # a tool root unlike gov's own, so no path can be guessed
# The two read shapes a correct build of units 4 and 9 spells for a pattern key (TOOL-dGroundRules-21 S27).
QUOTED_READS = {"an f-string's quoted segment": "value = resolve(f'budgets.\"{cap}\"')\n",
                "a name joined into a quoted segment": "value = resolve('budgets.\"' + name + '\"')\n"}


def run_reader_relocated(name):
    """`reader-coverage-relocated` (TOOL-dGroundRules-21 S25, S26): `landed-no-reader`'s repository with
    the kits at RELOCATED_PREFIX's tool root, the memory-tree kit's `tree_lib.py` beside the policy kit
    there. The reader-coverage arm must grade the landed owner, 1 key, and red it; with `tree_lib.py`
    absent it must refuse, one finding naming where the resolver looked. Never a population of 0.
    Each scenario runs inside `read_import_state`'s hold, closed first in its `finally`
    (TOOL-aDeferredReader-2 S1)."""
    checks = []
    for present in (True, False):
        t = Path(tempfile.mkdtemp(prefix="pol-"))
        scenario = "memory-tree beside it" if present else "memory-tree absent"
        held = read_import_state()
        try:
            kit = build_reader_coverage_repo(t, "landed-no-reader", prefix=RELOCATED_PREFIX, tree_lib=present)
            with contextlib.redirect_stdout(io.StringIO()):
                verdict, findings = run_arm(ARM["arm_reader_coverage"], t / "r", kit)
            said = "; ".join(f"{k}: {w}" for k, w in findings)
            ok = (verdict.startswith("1 finding(s) · 1 of ") and f"{RC_KEY} (owner {RC_OWNER}" in said if present
                  else verdict.startswith("1 finding(s)") and "looked in" in said and "memory-tree" in said)
            checks.append((scenario, "arm_reader_coverage at " + RELOCATED_PREFIX, bool(ok) and "not graded" not in verdict,
                           f"{verdict} · {said or 'no finding'}"))
        except subprocess.CalledProcessError as exc:
            checks.append((scenario, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
        finally:
            held.close()
            remove_repo(t)
    return print_checks(name, checks)


def run_reader_quoted(name):
    """`reader-quoted-pattern` (TOOL-dGroundRules-21 S27): a catalogue row `budgets.*` whose owner has
    landed, read by each of QUOTED_READS in a tracked consumer, must grade 1 key and find no reader
    missing; with neither planted it must red `budgets.*`. Each read runs inside
    `read_import_state`'s hold, closed first in its `finally` (TOOL-aDeferredReader-2 S1)."""
    checks = []
    for what, plant in (*QUOTED_READS.items(), ("no reader", None)):
        t = Path(tempfile.mkdtemp(prefix="pol-"))
        spec = ([("budgets.*", RC_OWNER)], "CLOSED", "CLOSED", {"consumer.py": plant} if plant else {}, None, 1)
        held = read_import_state()
        try:
            kit = build_reader_coverage_repo(t, name, spec=spec)
            with contextlib.redirect_stdout(io.StringIO()):
                n, findings = check_reader_coverage(t / "r", kit=kit)
            ok = n == 1 and (not findings if plant else len(findings) == 1 and ": budgets.* (owner " in findings[0])
            checks.append((what, "check_reader_coverage", ok, f"graded {n} · {'; '.join(findings) or 'no finding'}"))
        except (subprocess.CalledProcessError, policy.Refusal) as exc:
            checks.append((what, "the fixture", False, str(exc)))
        finally:
            held.close()
            remove_repo(t)
    return print_checks(name, checks)


# `reader-coverage-carried` (TOOL-dLandedOwners-1): a build run that landed with a unit carried forward.
RC_FOLDER = "memory/builds/bPlanted"
RC_UNIT_SPEC = RC_FOLDER + "/spec/2026-10-23-spec-TOOL-bPlanted-{}.md"
RC_UNIT_HEADER = "# TOOL-bPlanted-{} — a planted spec\n\n**Status:** {} · rev-1 · 2026-10-23 · node d · Tier-1 · base 0123abcd\n"
RC_ROSTER = ("# bPlanted\n\n<!-- roster:units -->\n\n| # | Unit |\n|---|---|\n| 1 | `TOOL-bPlanted-1` |\n"
             "| 2 | `TOOL-bPlanted-2` |\n\n<!-- /roster:units -->\n")
RC_ASK = "- TOOL-bPlanted-9 · filed 2026-10-23 · build every roster unit of this build from its spec\n"
RC_CONF = 'MEMORY_ROOT="memory"\nFAMILIES="tooling:TOOL"\n'
RC_RUN = "# bPlanted - run state\n\n## Run facts\nbase: {}\n"
# the status row disposing of RC_ASK: backlog.py's `extract_row` reads it as class status, verb WONTDO
RC_DISPOSAL = "- WONTDO · TOOL-bPlanted-9 · the ask is withdrawn\n"
# sub-case -> the count of keys graded, or the text the Refusal must name where it refuses. The last
# five each give one arm of the landed predicate a case that fails without it (TOOL-dLandedOwners-4).
RC_CARRIED = {"carried-landed": 1, "spec-run-landed": 0, "run-unlanded": 0, "base-unresolved": 0,
              "kit-modules-absent": "gen_build_index.py", "kit-root-threaded": 1, "landing-other-base": 0,
              "rotated-landed": 1, "disposed-ask-landed": 1, "roster-specced-landed": 1}
# `reader-coverage-deferred` (TOOL-aDeferredReader-1): the literal binding, deliberately not built from
# CARRIED_KEY_NODE, so a renamed constant reds the fixture instead of moving with the code.
RC_CARRIES = "**Carries:** node:policy-key.fixture.planted\n"
RC_DEFERRED_LINE = RC_UNIT_HEADER.format(2, "DEFERRED").split("\n\n", 1)[1]  # a bare status line reading DEFERRED
# a DEFERRED spec carrying the key, and a carry line `design_lib.CARRY` refuses: its node form needs a
# non-space character after the dot (TOOL-aDeferredReader-2 S3)
RC_PARKED = RC_UNIT_HEADER.format(3, "DEFERRED") + RC_CARRIES
RC_MALFORMED = "**Carries:** node:policy-key.\n"
# sub-case -> (units carrying RC_CARRIES, unit 2's working-tree token or None, the plant (path, text,
# staged) written after the push or None, the carriers the disposition line names in printed order, or
# () for the finding). Each sub-case after `carrier-mixed` gives one carrier rule a spec that is the
# key's only carrier, its plant or, for `carrier-unparsed-header`, unit 2's working-tree token, and
# `carriers-both-deferred` gives the sorted order two carriers print in.
RC_DEFERRED = {
    "carrier-deferred": ((2,), None, None, (RC_UNIT_SPEC.format(2),)),
    "carrier-inprogress": ((2,), "INPROGRESS", None, ()),
    "carrier-mixed": ((1, 2), None, None, ()),
    "carrier-untracked": ((), None, (RC_UNIT_SPEC.format(3), RC_PARKED, False), ()),
    "carrier-unmatched-name": ((), None, (RC_FOLDER + "/spec/notes.md", RC_PARKED, True), ()),
    "carrier-fenced": ((), None, (RC_UNIT_SPEC.format(2), RC_UNIT_HEADER.format(2, "DEFERRED") + "```\n" + RC_CARRIES + "```\n", False), ()),
    "carrier-malformed": ((2,), None, (RC_UNIT_SPEC.format(2), RC_UNIT_HEADER.format(2, "DEFERRED") + RC_CARRIES + RC_MALFORMED, False), (RC_UNIT_SPEC.format(2),)),
    "carrier-unparsed-header": ((2,), "PARKED", None, ()),
    # an unparsed header, then a DEFERRED status line that is not the status, one per clause of
    # read_spec_token (S7): fenced on raw line 5 pins the fence rule, unfenced on the sixth unfenced
    # line pins the five-line bound
    "carrier-fenced-header": ((2,), None, (RC_UNIT_SPEC.format(2), RC_UNIT_HEADER.format(2, "PARKED") + "```\n"
                              + RC_DEFERRED_LINE + "```\n" + RC_CARRIES, False), ()),
    "carrier-late-header": ((2,), None, (RC_UNIT_SPEC.format(2), RC_UNIT_HEADER.format(2, "PARKED") + RC_CARRIES
                            + "\n" + RC_DEFERRED_LINE, False), ()),
    "carrier-other-build": ((), None, ("memory/builds/bOther/spec/2026-10-23-spec-TOOL-bOther-1.md", RC_PARKED, True), ()),
    "carriers-both-deferred": ((1, 2), None, (RC_UNIT_SPEC.format(1), RC_UNIT_HEADER.format(1, "DEFERRED") + RC_CARRIES, False), (RC_UNIT_SPEC.format(1), RC_UNIT_SPEC.format(2))),
}


def build_carried_repo(t, case, carries=(), in_tree=None):
    """`case`'s repository at `t`/r: a kit copy whose catalogue holds RC_KEY owned by RC_OWNER and no
    consumer, a `.memory-tree.conf` declaring FAMILIES, the build README's `roster:units` pair at the
    base commit B on main, then a branch `run` committing `RUN.md` with `base: <B>` and the spec edits,
    merged into main with `--no-ff` (`run-unlanded` fast-forwarded) and pushed to one bare remote; then
    `read_tree_modules` of RUN_READER_MODULES (`kit-modules-absent` `tree_lib.py` alone) written
    untracked beside the kit copy. -> the kit copy.

    By sub-case (TOOL-dLandedOwners-4 S4 to S6): `spec-run-landed`, `roster-specced-landed` and
    `disposed-ask-landed` hold `BACKLOG.md` with RC_ASK at B, the last with RC_DISPOSAL after it;
    `spec-run-landed` and `disposed-ask-landed` hold no unit 2 spec at B and carry both units
    `DEFERRED` on `run`. After the landing merge, `landing-other-base` commits `RUN.md` with `base:`
    the merge itself, and `rotated-landed` renames `RUN.md` to `RUN.LANDED.<B's first 8 hex>.md`.

    Each unit in `carries` carries RC_CARRIES after its header on `run`; where `in_tree` names a token,
    unit 2's spec is rewritten with it in the working tree after the push, its RC_CARRIES line kept, so
    L still carries `DEFERRED` (TOOL-aDeferredReader-1 S3). At their defaults nothing changes."""
    repo = t / "r"
    own = (policy.run_git(KIT, "rev-parse", "--show-prefix") or "").strip()  # derived, never spelled
    kit = repo / own
    unspecced = case in ("spec-run-landed", "disposed-ask-landed")  # unit 2 has no spec at B
    files = {(kit / policy.CATALOGUE).relative_to(repo).as_posix():
             f'[[key]]\nname = "{RC_KEY}"\nallowed = ["a"]\ndefault = "a"\nowner = "{RC_OWNER}"\n\n',
             ".memory-tree.conf": RC_CONF, f"{RC_FOLDER}/README.md": RC_ROSTER,
             RC_UNIT_SPEC.format(1): RC_UNIT_HEADER.format(1, "OPEN")}
    if case in ("spec-run-landed", "roster-specced-landed", "disposed-ask-landed"):
        files[f"{RC_FOLDER}/BACKLOG.md"] = ("# bPlanted backlog\n\n" + RC_ASK
                                            + (RC_DISPOSAL if case == "disposed-ask-landed" else ""))
    if not unspecced:
        files[RC_UNIT_SPEC.format(2)] = RC_UNIT_HEADER.format(2, "OPEN")

    def write_files(plants):
        for rel, text in plants.items():
            Path(repo, rel).parent.mkdir(parents=True, exist_ok=True)
            Path(repo, rel).write_text(text, encoding="utf-8", newline="\n")
        run_fixture_git(repo, "add", "-A")

    run_fixture_git(t, "init", "-q", "--bare", "b.git")
    repo.mkdir(parents=True)
    run_fixture_git(repo, "init", "-q")
    run_fixture_git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    run_fixture_git(repo, "remote", "add", FIXTURE_REMOTE, (t / "b.git").as_posix())
    write_files(files)
    run_fixture_git(repo, "commit", "-q", "-m", "the run's base")
    base = "e" * 40 if case == "base-unresolved" else run_fixture_git(repo, "rev-parse", "HEAD")
    run_fixture_git(repo, "checkout", "-q", "-b", "run")
    write_files({f"{RC_FOLDER}/RUN.md": RC_RUN.format(base),
                 RC_UNIT_SPEC.format(1): RC_UNIT_HEADER.format(1, "DEFERRED" if unspecced else "CLOSED")
                 + (RC_CARRIES if 1 in carries else ""),
                 RC_UNIT_SPEC.format(2): RC_UNIT_HEADER.format(2, "DEFERRED") + (RC_CARRIES if 2 in carries else "")})
    run_fixture_git(repo, "commit", "-q", "-m", "the run")
    run_fixture_git(repo, "checkout", "-q", "main")
    run_fixture_git(repo, "merge", "-q", *(("--ff-only",) if case == "run-unlanded" else ("--no-ff", "-m", "land the run")), "run")
    if case == "landing-other-base":  # L's record carries the merge, the only landing merge's carries B
        write_files({f"{RC_FOLDER}/RUN.md": RC_RUN.format(run_fixture_git(repo, "rev-parse", "HEAD"))})
        run_fixture_git(repo, "commit", "-q", "-m", "the record names another base")
    elif case == "rotated-landed":  # L holds the rotated record alone
        run_fixture_git(repo, "mv", f"{RC_FOLDER}/RUN.md", f"{RC_FOLDER}/RUN.LANDED.{base[:8]}.md")
        run_fixture_git(repo, "commit", "-q", "-m", "rotate the run record")
    run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
    if in_tree:  # the working tree moves unit 2 out of DEFERRED, L does not
        Path(repo, RC_UNIT_SPEC.format(2)).write_text(RC_UNIT_HEADER.format(2, in_tree) + (RC_CARRIES if 2 in carries else ""),
                                                      encoding="utf-8", newline="\n")
    lib = resolve_kit_dir("memory-tree", "tree_lib.py", KIT)
    (kit.parent / lib.name).mkdir(parents=True, exist_ok=True)
    # A lone case resolves from this copy, so it holds every module RUN_READER_MODULES reach.
    modules = read_tree_modules(*RUN_READER_MODULES)
    for module, body in modules.items() if case != "kit-modules-absent" else [("tree_lib.py", modules["tree_lib.py"])]:
        sys.modules.pop(module.removesuffix(".py"), None)  # the next import in this sub-case reads this copy
        (kit.parent / lib.name / module).write_bytes(body)
    return kit


def run_reader_carried(name):
    """`check_reader_coverage` over one repository per RC_CARRIED sub-case, printing `case <name>: red|green`:
    `carried-landed` must grade RC_KEY and red it; `spec-run-landed`, `run-unlanded` and `base-unresolved`
    must grade nothing and print the announce line; `kit-modules-absent` must refuse, naming the
    memory-tree kit, `gen_build_index.py` and the kit copy's memory-tree directory as a POSIX path.
    Of TOOL-dLandedOwners-4's five, `landing-other-base` must grade nothing and the other four grade
    RC_KEY and red it; `kit-root-threaded` runs with check_policy's and policy's `resolve_kit_dir`
    swapped, for its one `check_reader_coverage` call and restored in a `finally`, for
    `resolve_copy_only`, which refuses every root but the kit copy's, so a load resolved from any
    other root, `policy.load_design_lib`'s included, is a Refusal and a WRONG (TOOL-aDeferredReader-1 S9). Each sub-case runs inside `read_import_state`'s hold, closed first in its `finally`, so the
    modules `build_carried_repo` evicts are put back and those read from the copy dropped
    (TOOL-aDeferredReader-2 S1)."""
    global resolve_kit_dir
    checks = []
    for case, want in RC_CARRIED.items():
        t = Path(tempfile.mkdtemp(prefix="pol-"))
        held = read_import_state()
        try:
            kit = build_carried_repo(t, case)
            copy = (kit.parent / resolve_kit_dir("memory-tree", "tree_lib.py", KIT).name).as_posix()
            saved, saved_policy = resolve_kit_dir, policy.resolve_kit_dir

            def resolve_copy_only(home, anchor, here):
                """`saved` from the kit copy alone: any other root is a LookupError naming it."""
                if Path(here).absolute() != Path(kit).absolute():
                    raise LookupError(f"{Path(here).absolute().as_posix()} is not the kit copy's root, "
                                      f"{Path(kit).absolute().as_posix()}")
                return saved(home, anchor, here)

            out = io.StringIO()
            try:
                if case == "kit-root-threaded":
                    resolve_kit_dir = policy.resolve_kit_dir = resolve_copy_only
                with contextlib.redirect_stdout(out):
                    n, findings = check_reader_coverage(t / "r", kit=kit)
            finally:
                resolve_kit_dir, policy.resolve_kit_dir = saved, saved_policy
            told = "so this arm checked nothing at" in out.getvalue()
            ok = n == want and (told or n) and (
                len(findings) == 1 and f": {RC_KEY} (owner {RC_OWNER}, landed at " in findings[0] if n else not findings)
            checks.append((f"case {case}: {'red' if findings else 'green'}", "check_reader_coverage", bool(ok),
                           f"graded {n} · " + ("; ".join(findings) or out.getvalue().strip().replace("\n", " · "))))
        except subprocess.CalledProcessError as exc:
            checks.append((f"case {case}: not built", "the fixture's git", False,
                           f"git exited {exc.returncode}: {(exc.stderr or '').strip() or '(no stderr)'}"))
        except policy.Refusal as exc:
            ok = isinstance(want, str) and "memory-tree" in exc.why and want in exc.why and copy in exc.why
            checks.append((f"case {case}: refused", "check_reader_coverage", ok, str(exc)))
        finally:
            held.close()
            remove_repo(t)
    return print_checks(name, checks)


def run_reader_deferred(name):
    """`check_reader_coverage` over `carried-landed` built per RC_DEFERRED sub-case, printing
    `case <name>: red|green` (TOOL-aDeferredReader-1 S3): each grades RC_KEY; a disposed sub-case has
    no finding and prints the disposition naming the carriers its `RC_DEFERRED` entry lists, the
    others hold the one no-reader finding and print no disposition. `carrier-mixed` separates `all` from `any`, `carrier-inprogress`
    reading the token from ignoring it. A sub-case's plant is written in the working tree after the
    push, and `git add`-ed where staged, so the landed revision never holds it. A disposed sub-case is
    judged by one line of stdout equal to the disposition naming its carriers in the order the
    fixture spells, never sorted here, so a third path or a reversed pair is a WRONG. A ValueError,
    `design_lib.DesignRefusal` among them, is a `case <name>: raised` WRONG and the run goes on. Each
    sub-case runs inside `read_import_state`'s hold, closed first in its `finally`
    (TOOL-aDeferredReader-2 S1, S3)."""
    checks = []
    for case, (carries, in_tree, plant, disposed) in RC_DEFERRED.items():
        t = Path(tempfile.mkdtemp(prefix="pol-"))
        held = read_import_state()
        try:
            kit = build_carried_repo(t, "carried-landed", carries=carries, in_tree=in_tree)
            if plant:
                rel, text, staged = plant
                Path(t, "r", rel).parent.mkdir(parents=True, exist_ok=True)
                Path(t, "r", rel).write_text(text, encoding="utf-8", newline="\n")
                if staged:
                    run_fixture_git(t / "r", "add", "--", rel)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                n, findings = check_reader_coverage(t / "r", kit=kit)
            told = out.getvalue()
            if disposed:
                ok = not findings and (f"reader coverage: {RC_KEY} (owner {RC_OWNER}) has no reader, and every spec "
                                       f"carrying it is DEFERRED: {', '.join(disposed)}") in told.splitlines()
            else:
                ok = (len(findings) == 1 and f": {RC_KEY} (owner {RC_OWNER}, landed at " in findings[0]
                      and findings[0].endswith("has no reader") and "every spec carrying it is DEFERRED" not in told)
            checks.append((f"case {case}: {'red' if findings else 'green'}", "check_reader_coverage", bool(ok and n == 1),
                           f"graded {n} · " + ("; ".join(findings) or told.strip().replace("\n", " · "))))
        except subprocess.CalledProcessError as exc:
            checks.append((f"case {case}: not built", "the fixture's git", False,
                           f"git exited {exc.returncode}: {(exc.stderr or '').strip() or '(no stderr)'}"))
        except policy.Refusal as exc:
            checks.append((f"case {case}: refused", "check_reader_coverage", False, str(exc)))
        except ValueError as exc:
            checks.append((f"case {case}: raised", "check_reader_coverage", False, f"{type(exc).__name__}: {exc}"))
        finally:
            held.close()
            remove_repo(t)
    return print_checks(name, checks)


# `reader-coverage-added` (TOOL-aPunctualDriver-4): a key the branch adds before its owner has landed.
RC_WAYS_OUT = ("ship its reader in this unit", "leave the row out and file an ask", "let a DEFERRED unit alone carry the key")
RC_LIVE = "has no reader yet, and a live unit carries it: "
RC_PARKED_LINE = "has no reader, and every spec carrying it is DEFERRED: "
# sub-case -> (the key's owner, whether main holds the key already, the carriers {unit: (token, the paths its
# Files touched declares, `{0}` the catalogue's, or None for no such sub-head)}, whether tracked code reads the
# key, the count graded, the text stdout holds or None, whether the key is a finding)
RC_ADDED = {
    "added-unread": (RC_OWNER, False, {}, False, 1, None, True),
    "added-read": (RC_OWNER, False, {}, True, 1, None, False),
    "added-by-own-spec": (RC_OWNER, False, {2: ("INPROGRESS", ("{0}", "consumer.py"))}, False, 1, None, True),
    "added-under-own-directory": (RC_OWNER, False, {2: ("INPROGRESS", ("{0}/../", "consumer.py"))}, False, 1, None, True),
    "added-under-own-glob": (RC_OWNER, False, {2: ("INPROGRESS", ("{0}/../*.toml", "consumer.py"))}, False, 1, None, True),
    "added-live-reader": (RC_OWNER, False, {2: ("SPECCED", ("consumer.py",)), 3: ("INPROGRESS", ("{0}",))}, False, 1,
                          RC_LIVE + RC_UNIT_SPEC.format(2), False),
    "added-no-path": (RC_OWNER, False, {2: ("SPECCED", None)}, False, 1, None, True),
    "added-deferred": (RC_OWNER, False, {2: ("DEFERRED", ("consumer.py",))}, False, 1,
                       RC_PARKED_LINE + RC_UNIT_SPEC.format(2), False),
    "added-closed-beside-deferred": (RC_OWNER, False, {2: ("CLOSED", ("consumer.py",)), 3: ("DEFERRED", ("consumer.py",))},
                                     False, 1, None, True),
    "added-foreign-owner": ("bAbsent", False, {}, False, 0, None, False),
    "added-on-main": (RC_OWNER, True, {}, False, 0, None, False),
}
# sub-case -> (the bytes main's catalogue holds, None for no catalogue there, or RC_NO_REMOTE for a clone with its
# remote removed, the reason nothing was compared, `{0}` the base's short sha and `{1}` the catalogue's path)
RC_NO_REMOTE = object()
RC_UNCOMPARED = {
    "added-no-remote": (RC_NO_REMOTE, "no remote to compare against"),
    "added-no-catalogue": (None, "{0} holds no {1}"),
    "added-not-toml": (b"[[key\n", "{1} at {0} does not parse: "),
    "added-not-utf8": (b"# \xff\n", "{1} at {0} does not parse: "),
}


def run_reader_added(name):
    """`check_reader_coverage` over one repository per RC_ADDED sub-case, printing `case <name>: red|green`:
    `build_reader_coverage_repo`'s, its owner build not landed, then a branch whose commit appends RC_KEY's
    row to the catalogue where main lacks it, with the carriers and the consumer. Each sub-case is judged by
    the count graded, equal to the count the added line prints, by the one finding, which holds each of
    RC_WAYS_OUT, and by the line stdout holds, the only one of its kind. An RC_UNCOMPARED sub-case adds an
    unread key over a main no catalogue is read from: it grades none, finds none, and prints its reason in
    the one line that says so, in place of the added line. Each runs inside
    `read_import_state`'s hold, closed first in its `finally` (TOOL-aDeferredReader-2 S1)."""
    checks = []
    uncompared = dict.fromkeys(RC_UNCOMPARED, (RC_OWNER, False, {}, False, 0, None, False))
    for case, (owner, on_main, carriers, read, want_n, told, red) in {**RC_ADDED, **uncompared}.items():
        t = Path(tempfile.mkdtemp(prefix="pol-"))
        held = read_import_state()
        try:
            rows = [("fixture.standing", "bAbsent"), *([(RC_KEY, owner)] if on_main else [])]
            kit = build_reader_coverage_repo(t, name, spec=(rows, "OPEN", "OPEN", {}, None, want_n))
            repo, catalogue = t / "r", kit / policy.CATALOGUE
            path, standing = catalogue.relative_to(repo).as_posix(), catalogue.read_text(encoding="utf-8")
            on_base, reason = RC_UNCOMPARED.get(case, (None, None))
            if reason and on_base is RC_NO_REMOTE:
                run_fixture_git(repo, "remote", "remove", FIXTURE_REMOTE)
            elif reason:
                catalogue.unlink() if on_base is None else catalogue.write_bytes(on_base)
                run_fixture_git(repo, "add", "-A", "--", path)
                run_fixture_git(repo, "commit", "-q", "-m", "main's catalogue is not read")
                run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
            base = run_fixture_git(repo, "rev-parse", "HEAD")
            run_fixture_git(repo, "checkout", "-q", "-b", "unit")
            files = {RC_UNIT_SPEC.format(u): RC_UNIT_HEADER.format(u, token) + RC_CARRIES + ("" if paths is None else
                     "\n### Files touched\n\n" + "".join(f"- `{x.format(path)}`\n" for x in paths))
                     for u, (token, paths) in carriers.items()}
            files["consumer.py"] = RC_CALL if read else "value = 1\n"
            if not on_main:
                files[path] = standing + f'[[key]]\nname = "{RC_KEY}"\nallowed = ["a"]\ndefault = "a"\nowner = "{owner}"\n\n'
            for rel, text in files.items():
                Path(repo, rel).write_text(text, encoding="utf-8", newline="\n")
            run_fixture_git(repo, "add", "--", *files)
            run_fixture_git(repo, "commit", "-q", "-m", "the unit's pass")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                n, findings = check_reader_coverage(repo, kit=kit)
            lines = out.getvalue().splitlines()
            told_lines = [x for x in lines if RC_LIVE in x or RC_PARKED_LINE in x]
            said = [x for x in lines if x.startswith("reader coverage: no added key was graded: ") or " key(s) added since " in x]
            want = (f"reader coverage: no added key was graded: {reason.format(base[:8], path)}" if reason else
                    f"reader coverage: {want_n} key(s) added since {base[:8]}")
            ok = (n == want_n and len(said) == 1 and (said[0].startswith(want) if reason else said[0] == want)
                  and len(told_lines) == (told is not None) and all(x.endswith(told) for x in told_lines)
                  and (len(findings) == 1 and f": {RC_KEY} (owner {owner}, added since {base[:8]}) has no reader: " in findings[0]
                       and all(w in findings[0] for w in RC_WAYS_OUT) if red else not findings))
            checks.append((f"case {case}: {'red' if findings else 'green'}", "check_reader_coverage", bool(ok),
                           f"graded {n} · " + ("; ".join(findings) or " · ".join(lines))))
        except subprocess.CalledProcessError as exc:
            checks.append((f"case {case}: not built", "the fixture's git", False,
                           f"git exited {exc.returncode}: {(exc.stderr or '').strip() or '(no stderr)'}"))
        except policy.Refusal as exc:
            checks.append((f"case {case}: refused", "check_reader_coverage", False, str(exc)))
        finally:
            held.close()
            remove_repo(t)
    return print_checks(name, checks)


# `reader-coverage-declared` (TOOL-dLandedOwners-3): a key read only outside the scanned code, declared
# in UNSCANNED_LIST. The planted instrument sits under the memory root, which the scan never reads.
RD_INSTRUMENT = "memory/builds/bPlanted/build/instrument.py"
# case -> (the planted spec's token, landed and in the tree, the tracked files planted {path: text},
# the list's text, the texts each one finding holds, the count of keys graded, the text stdout holds)
RD_CASES = {
    "declared-outside": ("CLOSED", {RD_INSTRUMENT: 'APPROVAL = "author-recorded"\n'},
                         f"# a planted list\n\n{RC_KEY} {RD_INSTRUMENT} the instrument applies the value\n", (), 1,
                         f"declared outside the scan at {RD_INSTRUMENT}: the instrument applies the value"),
    "declared-unlanded": ("OPEN", {}, f"{RC_KEY} {RD_INSTRUMENT} the instrument applies the value\n", (), 0,
                          "so this arm checked nothing at"),
    "declared-and-read": ("CLOSED", {RD_INSTRUMENT: 'APPROVAL = "author-recorded"\n', "consumer.py": RC_CALL},
                          f"{RC_KEY} {RD_INSTRUMENT} the instrument applies the value\n", ("and the scan reads it",), 1, ""),
    "declared-untracked": ("CLOSED", {}, f"{RC_KEY} {RD_INSTRUMENT} the instrument applies the value\n",
                           ("which is not a tracked file",), 1, ""),
    "declared-scanned": ("CLOSED", {"consumer.py": "value = 1\n"}, f"{RC_KEY} consumer.py the consumer applies the value\n",
                         ("which the scan reads",), 1, ""),
    "declared-malformed": ("CLOSED", {RD_INSTRUMENT: 'APPROVAL = "author-recorded"\n'}, f"{RC_KEY} {RD_INSTRUMENT}\n",
                           ("is not a row", "has no reader"), 1, ""),
    "declared-unknown": ("CLOSED", {RD_INSTRUMENT: 'APPROVAL = "author-recorded"\n', "consumer.py": RC_CALL},
                         f"fixture.absent {RD_INSTRUMENT} the instrument applies the value\n",
                         ("which no catalogue row names",), 1, ""),
    "declared-twice": ("CLOSED", {RD_INSTRUMENT: 'APPROVAL = "author-recorded"\n'},
                       f"{RC_KEY} {RD_INSTRUMENT} the instrument applies the value\n" * 2,
                       ("a second time, first at line",), 1, ""),
}


def run_reader_declared(name):
    """`check_reader_coverage` over one repository per RD_CASES case, `build_reader_coverage_repo`'s with
    the case's list written to UNSCANNED_LIST in the kit copy, printing `case <name>: red|green`: a case
    passes when its findings are as many as its texts, each text is held by one finding, it grades its
    count of keys, and its stdout holds its text, the disposition line or the announce line. Each case
    runs inside `read_import_state`'s hold, closed first in its `finally` (TOOL-aDeferredReader-2 S1)."""
    checks = []
    for case, (token, plants, listed, texts, want_n, told) in RD_CASES.items():
        t = Path(tempfile.mkdtemp(prefix="pol-"))
        held = read_import_state()
        try:
            kit = build_reader_coverage_repo(t, name, spec=([(RC_KEY, RC_OWNER)], token, token, plants, None, want_n))
            (kit / UNSCANNED_LIST).write_text(listed, encoding="utf-8", newline="\n")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                n, findings = check_reader_coverage(t / "r", kit=kit)
            ok = (n == want_n and len(findings) == len(texts) and told in out.getvalue()
                  and all(any(x in f for f in findings) for x in texts))
            checks.append((f"case {case}: {'red' if findings else 'green'}", "check_reader_coverage", ok,
                           f"graded {n} · " + ("; ".join(findings) or out.getvalue().strip().replace("\n", " · "))))
        except subprocess.CalledProcessError as exc:
            checks.append((f"case {case}: not built", "the fixture's git", False,
                           f"git exited {exc.returncode}: {(exc.stderr or '').strip() or '(no stderr)'}"))
        except policy.Refusal as exc:
            checks.append((f"case {case}: refused", "check_reader_coverage", False, str(exc)))
        finally:
            held.close()
            remove_repo(t)
    return print_checks(name, checks)


# ---- the catalogue's reader join (KICK-dKeptSession-19) -----------------------------------------

RJ_OWNER = "dKeptSession"
RJ_ROW = f'\n[[key]]\nname = "{PLANTED}"\nallowed = ["a"]\ndefault = "a"\nowner = "{RJ_OWNER}"\n'
RJ_BLANK_CONF = 'DESIGN_RECORD=""\nDESIGN_BASELINE=""\nDESIGN_VIEW=""\nDESIGN_NODES=""\n'
RJ_ARM_LINE = "policy-check: arm_reader_join · not graded · "


def render_join_design(named):
    """A design of `read_design`'s shape, `{"builds": ...}`, holding one clause per (owner, key) pair
    of `named`, the clause naming that key in backticks, and a clause on RJ_OWNER's row naming no
    catalogue key, so the planted row's owner is a build of the view."""
    builds = {RJ_OWNER: {"cl-dFixture-0000": ("the fixture's clause names `zz.nothing`", "", "baseline")}}
    for n, (owner, key) in enumerate(named, 1):
        builds.setdefault(owner, {})[f"cl-dFixture-{n:04d}"] = (f"the fixture's clause names `{key}`", "", "baseline")
    return {"builds": builds}


def run_reader_join(name):
    """`reader-join` (KICK-dKeptSession-19 AC2, AC3): `build_legacy_repo`'s copy, gov's registration of
    the `unnamed-keys` population among its registry's, a design the case builds naming the
    catalogue's first row on its owner's row, and the population's home seeded by the factory's
    `seed_population` over that design, its seed argv printing the case's derivation, committed and
    pushed as its base (KICK-dKeptSession-69 S6). `check_unnamed_list` must be green unplanted; red naming a planted RJ_OWNER row no clause names `unnamed and not listed`; red naming a
    listed key `stale` once a clause on its owner's row names it; and red naming the planted row `added
    to a shrink-only list above the base` once its name is added to the list copy, all inside
    `read_import_state`'s hold, since the copy's ledger factory is imported here. `reader-join-blank`
    (AC6): `check_policy.py --repo` over a scratch repository whose `.memory-tree.conf` leaves every
    DESIGN_* key blank prints `arm_reader_join · not graded` naming the blank keys, no finding under it."""
    if name == "reader-join-blank":
        t = Path(tempfile.mkdtemp(prefix="pol-"))
        try:
            Path(t, ".memory-tree.conf").write_text(RJ_BLANK_CONF, encoding="utf-8", newline="\n")
            run_fixture_git(t, "init", "-q")
            run_fixture_git(t, "add", "-A")
            run_fixture_git(t, "commit", "-q", "-m", "a conf leaving every DESIGN_* key blank")
            rc, out = run_case_argv(t, [sys.executable, KIT / "check_policy.py", "--repo", t])
            lines = out.split("\n")
            at = next((i for i, ln in enumerate(lines) if ln.startswith(RJ_ARM_LINE)), None)
            told = at is not None and "DESIGN_" in lines[at]
            under = at is not None and at + 1 < len(lines) and lines[at + 1].startswith("  ")
            seen = lines[at] if at is not None else f"no {RJ_ARM_LINE.strip()} line (exit {rc})"
            checks = [("blank DESIGN_* keys", "check_policy.py --repo", told and not under,
                       seen + (" · a finding under it" if under else ""))]
        except subprocess.CalledProcessError as exc:
            checks = [(name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}")]
        finally:
            remove_repo(t)
        return print_checks(name, checks)
    import dataclasses
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    held = read_import_state()
    try:
        kit = build_legacy_repo(t, LEGACY_GATE, True)
        repo = t / "r"
        rows = policy.load_catalogue(kit)
        first = next(r for r in rows if r.get("name") and r.get("owner"))
        design = render_join_design([(first["owner"], first["name"])])
        ll, reg = policy.read_legacy_registration(repo, kit, policy.UNNAMED_POPULATION)
        derived = t / "derived.txt"  # the seed's rows over the case's design, outside the repository
        derived.write_text("".join(f"{n}\t1\n" for n in policy.derive_unnamed_keys(rows, design)),
                           encoding="utf-8", newline="\n")
        argv = (sys.executable, "-c", "import sys; sys.stdout.write(open(sys.argv[1], encoding='utf-8').read())",
                str(derived))
        sha = run_fixture_git(repo, "rev-parse", "HEAD")
        said, armed = ll.seed_population(repo, dataclasses.replace(reg, seed=argv), sha)
        if not armed or not said.startswith(f"armed {policy.UNNAMED_POPULATION} "):
            raise RuntimeError(f"the seed said {said!r}")
        run_fixture_git(repo, "add", "-A")
        run_fixture_git(repo, "commit", "-q", "-m", "the unnamed-keys list, seeded over the case's design")
        run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
        cat, listed = kit / policy.CATALOGUE, Path(repo, reg.home)
        saved = {p: p.read_bytes() for p in (cat, listed)}
        names = {k[0] for k in ll.read_ledger(repo, reg)[0]}
        stale = next(r for r in rows if r.get("name") in names and r.get("owner"))

        def check_join_case(scenario, key, needle, plant_design=design):
            findings, note = policy.check_unnamed_list(repo, kit, plant_design)
            ok = (not findings) if key is None else any(k == key and needle in why for k, why in findings)
            seen = "; ".join(f"{k}: {why}" for k, why in findings) or f"no finding · {note}"
            checks.append((scenario, "check_unnamed_list", ok, seen))
            for p, b in saved.items():
                p.write_bytes(b)

        check_join_case("unplanted: green", None, "")
        write_edit(cat, lambda s: s + RJ_ROW)
        check_join_case(f"a {RJ_OWNER} row no clause names", PLANTED, policy.UNNAMED_WHY)
        check_join_case("a clause naming a listed key", stale["name"], "stale",
              render_join_design([(first["owner"], first["name"]), (stale["owner"], stale["name"])]))
        write_edit(cat, lambda s: s + RJ_ROW)
        write_edit(listed, lambda s: s + f"{PLANTED}\t1\t{sha}\tseeded\n")
        check_join_case("the list grown above its base", PLANTED, "added to a shrink-only list above the base")
        check_join_case("put back: green", None, "")
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    except (RuntimeError, policy.Refusal) as exc:
        checks.append((name, "the population's seed", False, str(exc)))
    finally:
        held.close()
        remove_repo(t)
    return print_checks(name, checks)


# ---- the agent limit (TOOL-dGroundRules-10) ------------------------------------------------------

LIMIT_POLICY = "[runtime]\nagents-in-flight = {n}\n"
# The handoff case's task carries no prompt writer's framing, which rule 6 asks for under the default author.
LIMIT_AUTHOR = '\n[prompts]\nauthor = "requesting-worker-rendered"\n'
# TOOL-dBoundRoles-25: the rules the hook cases judge are the roles kit's spawn guard's, which reads the hooks
# kit's scratch-guard.js exports; each is copied to its own kit's path, so the pack finds the hooks kit and the
# hooks kit this kit's copy, as they find each other in gov's tree. The spawn guard's refusals are texts of the
# messages.json beside it, filled by the hooks kit's render-message.js, so both are copied (TOOL-dSteadyHold-9).
HOOK_FILES = (("roles", "roles_lib.py", "spawn-guard.js"), ("roles", "roles_lib.py", "messages.json"),
              ("hooks", "scratch-guard.js", "scratch-guard.js"), ("hooks", "scratch-guard.js", "render-message.js"))
SETTINGS_FILE = (".claude", "settings.json")
SETTINGS_LOCAL = (".claude", "settings.local.json")
# The retired print mode's flag in two halves, so the grep `limit-hook-env-cap` runs over the tool root
# finds no carrier of it here either.
RETIRED_FLAG = "--print" + "-cap"
HANDOFF_ROLE = "## Role\n\nYou research.\n\n"
HANDOFF_TASK = "## Task\n\nThis handoff is for build `bxFix`, unit `T-1`.\n"
HANDOFF_FILE = "memory/builds/bxFix/prompts/2026-10-24-prompt-T-1-researcher.md"
HARNESS_FILE = "harness/h.js"
HARNESS_TEXT = "export const meta = { name: 'h', description: 'one agent' }\nconst s = await agent('one')\n"
# The role carries the `role-sha` of HANDOFF_ROLE, which the spawn guard compares with the marker's
# (TOOL-dBoundRoles-6 S6), so the admitted spawn is one rule 6 admits on the role text too.
LIMIT_ROLES = {"roles": {"gov-researcher": {"agent": True, "workflow": "research", "writes": "none",
                                            "role-sha": hashlib.sha256(HANDOFF_ROLE.encode("utf-8")).hexdigest()[:12]}},
               "harnesses": [HARNESS_FILE]}
# A verifier split at 6 (TOOL-dGroundRules-18 AC3), which rule 2 judges against MAX_VERIFIERS whatever the limit.
VERIFIER_SPLIT = ("const K = 6\nconst g = chunk(all, Math.ceil(all.length / K)) // gov:fixed-verifiers\n"
                  "const r = await boundedParallel(g.map((x) => () => agent(x)), 5)\n")


def write_settings(repo, env, rel=SETTINGS_FILE):
    """`.claude/settings.json`, or the file `rel` names, holding `env` as its env, or `{}` for None."""
    Path(repo, rel[0]).mkdir(exist_ok=True)
    Path(repo, *rel).write_text(json.dumps({} if env is None else {"env": env}, indent=2) + "\n",
                                encoding="utf-8", newline="\n")


def render_limit_env(n):
    return {v: str(n) for v in policy.SETTINGS_VARS}


def render_limit_seen(tool, n):
    """The two lines rule 7's refusal prints for the refused `tool` and the landed limit `n` it compared
    the settings against, the values its message lists in that order (TOOL-dSteadyHold-9)."""
    return f"\n{tool}\n{n}\n"


def write_hook_copies(repo):
    """HOOK_FILES, the spawn guard first, copied into `repo` at their kits' own paths, CRLF folded;
    -> the spawn guard's copy."""
    hook = None
    for home, anchor, name in HOOK_FILES:
        src = resolve_kit_dir(home, anchor, KIT)
        dst = Path(repo) / (policy.run_git(src, "rev-parse", "--show-prefix") or "").strip()
        dst.mkdir(parents=True, exist_ok=True)
        (dst / name).write_bytes((Path(src) / name).read_bytes().replace(b"\r\n", b"\n"))
        hook = hook or dst / name
    return hook


def build_limit_repo(path, policy_text, conf=None, mirror=True):
    """A git repository at `path` on `main`, no remote, so local main is its landed revision: this
    kit's reader, mirror helper and shim beside its catalogue at the kit's own path, the roles kit's
    spawn-guard.js and the hooks kit's scratch-guard.js at theirs, `policy_text` as the policy file (None: none) and
    `conf` as `.agent-cap.conf`, committed; then, when `mirror`, the mirror rendered at that commit,
    committed over it: a malformed conf refuses the render (TOOL-dGroundRules-15), so its case has none.
    -> (repo, kit copy, hook copy)."""
    path.mkdir()
    kit = path / (policy.run_git(KIT, "rev-parse", "--show-prefix") or "").strip()
    kit.mkdir(parents=True, exist_ok=True)
    for f in (policy.CATALOGUE, *MIRROR_KIT_FILES):
        (kit / f).write_bytes((Path(KIT) / f).read_bytes().replace(b"\r\n", b"\n"))
    hook = write_hook_copies(path)
    if policy_text is not None:
        write_policy(path, policy_text)
    if conf is not None:
        Path(path, policy.LEGACY_FANOUT).write_bytes(conf.encode("utf-8"))
    run_fixture_git(path, "init", "-q")
    run_fixture_git(path, "symbolic-ref", "HEAD", "refs/heads/main")
    run_fixture_git(path, "add", "-A")
    run_fixture_git(path, "commit", "-q", "-m", "the agent limit's fixture")
    if not mirror:
        return path, kit, hook
    Path(path, *MIRROR_FILE).parent.mkdir(exist_ok=True)
    Path(path, *MIRROR_FILE).write_bytes(policy.render_mirror(path, "HEAD"))
    run_fixture_git(path, "add", "-A")
    run_fixture_git(path, "commit", "-q", "-m", "its mirror")
    return path, kit, hook


def check_hook_call(scenario, what, hook, payload, want, env=None, args=(), cwd=None):
    """`node <hook> <args>` in `cwd` with the JSON `payload` on stdin -> (scenario, what, ok, what it
    observed), `want` judging (exit code, stderr). CLAUDE_PROJECT_DIR is dropped, so rule 6 reads the
    payload cwd alone."""
    env = {k: v for k, v in (env or os.environ).items() if k != "CLAUDE_PROJECT_DIR"}
    try:
        p = subprocess.run(["node", str(hook), *args], input=json.dumps(payload), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env, cwd=cwd)
        rc, err = p.returncode, p.stderr.replace("\r", "")
    except OSError as exc:
        rc, err = None, f"node did not run: {exc}"
    return scenario, what, want(rc, err), f"exit {rc} · stderr {err.strip()[:400] or '(none)'!r}"


def render_workflow(repo, script):
    return {"tool_name": "Workflow", "cwd": str(repo), "tool_input": {"script": script}}


def render_spawn(repo, uid, prompt="x", **extra):
    return {"tool_name": "Agent", "cwd": str(repo), "session_id": "limit-s", "prompt_id": "limit-p",
            "tool_use_id": uid, "tool_input": {"prompt": prompt, **extra}}


def write_handoff_fixture(repo):
    """The roles index, one handoff prompt file and one harness of `limit-hook-admits-eight`, the marker
    and digest computed as the renderer defines them. -> the Agent call's `tool_input`."""
    digest = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]  # noqa: E731
    marker = (f"<!-- gov:handoff role=gov-researcher build=bxFix unit=T-1 path={HANDOFF_FILE} "
              f"role-sha={digest(HANDOFF_ROLE)} task-sha={digest(HANDOFF_TASK)} -->")
    for rel, text in ((HANDOFF_FILE, f"**Serves:** journal T-1\n\n# a handoff\n\n{marker}\n\n{HANDOFF_ROLE}{HANDOFF_TASK}"),  # census: kept cause-writer fixture: the handoff record its fixture plants
                      (HARNESS_FILE, HARNESS_TEXT), (".claude/roles.json", json.dumps(LIMIT_ROLES))):
        Path(repo, rel).parent.mkdir(parents=True, exist_ok=True)
        Path(repo, rel).write_text(text, encoding="utf-8", newline="\n")
    return {"subagent_type": "gov-researcher", "description": "bxFix · T-1 · research", "prompt": f"{marker}\n\n{HANDOFF_TASK}"}


def run_limit_case(name):
    """One planted repository per `limit-` case (TOOL-dGroundRules-10), judged by exit code and the
    text each criterion names. The conf cases read `policy.py get` at the landed revision; the render
    case commits two policy values; the hook cases run the roles kit's spawn-guard.js beside a copy of
    this kit, so rule 7 reads the fixture's own landed limit, with each payload's cwd the fixture."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    default = next(r["default"] for r in policy.load_catalogue(KIT) if r.get("name") == AGENTS_KEY)
    has = lambda *needles: lambda rc, err: rc == 2 and all(n in err for n in needles)  # noqa: E731
    admits = lambda rc, err: rc == 0  # noqa: E731
    try:
        if name == "limit-conf-lowers":
            repo, kit, _hook = build_limit_repo(t / "r", None, "FANOUT_CAP=2\n")
            checks += [check_get(name, repo, [AGENTS_KEY], lambda rc, o, e: rc == 0 and o == "2\n", kit=kit),
                       check_get(name, repo, [AGENTS_KEY, "--explain"], lambda rc, o, e: rc == 0
                                 and f"lowered to 2 by FANOUT_CAP at {policy.LEGACY_FANOUT}:1" in e, kit=kit)]
        elif name == "limit-conf-no-raise":
            repo, kit, _hook = build_limit_repo(t / "r", None, "# a lower-only home\nFANOUT_CAP=8\n")
            checks.append(check_get(name, repo, [AGENTS_KEY, "--explain"], lambda rc, o, e: rc == 0
                                    and o == f"{default}\n" and f"FANOUT_CAP=8 at {policy.LEGACY_FANOUT}:2 does not lower it" in e,
                                    kit=kit))
        elif name == "limit-conf-malformed":
            repo, kit, _hook = build_limit_repo(t / "r", None, "FANOUT_CAP=abc\n", mirror=False)
            refused = f"policy: refused · {policy.LEGACY_FANOUT}:1 · FANOUT_CAP must be an integer of at least 1"
            checks += [check_get(name, repo, [AGENTS_KEY], lambda rc, o, e: rc == 2 and not o and e.strip() == refused,
                                 kit=kit),
                       check_get(name, repo, ["--print"], lambda rc, o, e: rc == 2 and not o and e.strip() == refused,
                                 kit=kit, verb="mirror")]
        elif name in ("limit-conf-mirror", "limit-conf-last-valid"):
            # The lowering's one home is resolve_read (TOOL-dGroundRules-15): the mirror, rendered
            # through it, must hold what `get` prints, read by the helper from that fresh mirror.
            if name == "limit-conf-mirror":
                n, source = 2, "default"
                repo, kit, _hook = build_limit_repo(t / "r", None, f"FANOUT_CAP={n}\n")
            else:
                n, source = 3, "last-valid"
                repo, kit, _hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=6))
                for rel, text, what in ((policy.LEGACY_FANOUT, f"FANOUT_CAP={n}\n", "the conf"),
                                        (POLICY_REL, MALFORMED, "a malformed policy file")):
                    Path(repo, rel).write_text(text, encoding="utf-8", newline="\n")
                    run_fixture_git(repo, "add", "-A")
                    run_fixture_git(repo, "commit", "-q", "-m", what)
                Path(repo, *MIRROR_FILE).write_bytes(policy.render_mirror(repo, "HEAD"))
                run_fixture_git(repo, "commit", "-q", "-am", "its mirror")
            lowered = f"lowered to {n} by FANOUT_CAP at {policy.LEGACY_FANOUT}:1"
            checks += [
                check_get(name, repo, [AGENTS_KEY, "--explain"], lambda rc, o, e: rc == 0 and o == f"{n}\n"
                          and f" · {source} · " in e and lowered in e, kit=kit),
                check_run(name, f"policy-mirror.js get {AGENTS_KEY} --explain",
                          ["node", str(kit / "policy-mirror.js"), "get", AGENTS_KEY, "--repo", str(repo), "--explain"],
                          lambda rc, o, e: rc == 0 and o == f"{n}\n" and f" · {source} · " in e and lowered in e
                          and "mirror absent at" not in e and "mirror stale at" not in e)]
        elif name == "limit-settings-render":
            repo, kit, _hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=8))
            settings = Path(repo, *SETTINGS_FILE)
            read_env = lambda: json.loads(settings.read_text(encoding="utf-8")).get("env", {})  # noqa: E731
            checks.append(check_get("at 8", repo, ["--write"], lambda rc, o, e: rc == 0, kit=kit, verb="settings"))
            checks.append(("at 8", "both env keys", read_env() == render_limit_env(8), f"env {read_env()}"))
            write_policy(repo, LIMIT_POLICY.format(n=6))
            run_fixture_git(repo, "commit", "-q", "-am", "a policy write of 6")
            checks.append(check_get("after 6", repo, ["--check"], lambda rc, o, e: rc == 1 and all(
                f"env.{v} is \"8\", {AGENTS_KEY} resolves 6" in o for v in policy.SETTINGS_VARS), kit=kit, verb="settings"))
            checks.append(check_get("after 6", repo, ["--write"], lambda rc, o, e: rc == 0, kit=kit, verb="settings"))
            checks.append(("after 6", "both env keys", read_env() == render_limit_env(6), f"env {read_env()}"))
            checks.append(check_get("after 6", repo, ["--check"], lambda rc, o, e: rc == 0, kit=kit, verb="settings"))
        elif name == "limit-settings-trailer":
            # TOOL-aLighterUnit-4 S2: `attribution.commit` is rendered from the charter's trailer and compared with it.
            repo, kit, _hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=8))
            settings, charter = Path(repo, *SETTINGS_FILE), Path(repo, "AGENTS.md")
            line = "- **Commit trailer:** every agent commit ends with `{}`.\n"
            first, second = (f"Co-Authored-By: Agent {n} <agent@policy-fixture.invalid>" for n in ("One", "Two"))
            planted = {"hooks": {"Stop": [{"matcher": "*", "hooks": []}]}, "attribution": {"pr": "a pr line"}}
            settings.parent.mkdir(exist_ok=True)
            settings.write_text(json.dumps(planted), encoding="utf-8", newline="\n")
            charter.write_text(line.format(first), encoding="utf-8", newline="\n")
            run_settings = lambda what, mode, want: checks.append(  # noqa: E731
                check_get(what, repo, [mode], want, kit=kit, verb="settings"))
            fresh = lambda rc, o, e: rc == 0 and "attribution.commit" not in o  # noqa: E731
            unread = lambda rc, o, e: rc == 0 and "attribution.commit not compared: " in o  # noqa: E731
            run_settings("no memory-tree kit", "--write", lambda rc, o, e: rc == 0 and "attribution.commit not written: " in o)
            run_settings("no memory-tree kit", "--check", unread)
            src = resolve_kit_dir("memory-tree", "commit_trailers.py", KIT)
            dst = repo / (policy.run_git(src, "rev-parse", "--show-prefix") or "").strip()
            dst.mkdir(parents=True, exist_ok=True)
            (dst / "commit_trailers.py").write_bytes((src / "commit_trailers.py").read_bytes().replace(b"\r\n", b"\n"))
            run_settings("the key absent", "--check", lambda rc, o, e: rc == 1
                         and f"attribution.commit is absent, the charter says {first}" in o)
            run_settings("the key absent", "--write", lambda rc, o, e: rc == 0)
            run_settings("the key written", "--check", fresh)
            charter.write_text(line.format(second), encoding="utf-8", newline="\n")
            run_settings("the trailer changed", "--check", lambda rc, o, e: rc == 1
                         and f'attribution.commit is "{first}", the charter says {second}' in o)
            run_settings("the trailer changed", "--write", lambda rc, o, e: rc == 0)
            run_settings("the trailer written", "--check", fresh)
            held = json.loads(settings.read_text(encoding="utf-8"))
            checks.append(("the trailer written", "the planted hook and attribution.pr kept", held == {
                **planted, "attribution": {"pr": "a pr line", "commit": second}, "env": render_limit_env(8)}, f"holds {held}"))
            charter.write_text("# a charter with no trailer\n", encoding="utf-8", newline="\n")
            run_settings("no trailer in the charter", "--check", unread)
            settings.write_text('{"attribution": "off"}', encoding="utf-8", newline="\n")
            run_settings("attribution is a string", "--write", lambda rc, o, e: rc == 2 and "attribution is an object" in e)
        elif name == "limit-hook-admits-eight":
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=8) + LIMIT_AUTHOR, "FANOUT_CAP=8\n")
            checks.append(check_get("at 8", repo, ["--write"], lambda rc, o, e: rc == 0, kit=kit, verb="settings"))
            spawn = write_handoff_fixture(repo)
            # TOOL-dBoundRoles-25 S3: a declared harness is admitted only at its landed blob, and local main is
            # this repository's landed revision, so the harness the fixture wrote is committed before it is called.
            run_fixture_git(repo, "add", "-A")
            run_fixture_git(repo, "commit", "-q", "-m", "the handoff and the registered harness")
            checks += [check_hook_call(name, "a handoff-valid Agent call", hook,
                                       {**render_spawn(repo, "u8"), "tool_input": spawn}, admits),
                       check_hook_call(name, "the registered harness", hook, {
                           "tool_name": "Workflow", "cwd": str(repo), "tool_input": {
                               "scriptPath": str(Path(repo, HARNESS_FILE)), "args": {"roles": {"r": "gov-researcher"}}}}, admits)]
        elif name == "limit-hook-six-spawns":
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            write_settings(repo, render_limit_env(2))
            checks += [check_hook_call(name, f"spawn {i} of one prompt", hook, render_spawn(repo, f"u{i}"), admits)
                       for i in range(1, 7)]
            ledger = Path(run_fixture_git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir"), "agent-cap")
            checks.append((name, "no slot ledger under the git common dir", not ledger.exists(),
                           f"{ledger.as_posix()} {'exists' if ledger.exists() else 'is absent'}"))
        elif name == "limit-hook-rules-kept":
            # Every row ADMITS since TOOL-dFairHearing-16: rules 1 and 3 retired, and rules 2 and 5 left
            # the hook for the review kit, whose two checkers `limit-hook-writer-split` runs: the verifier
            # fan-out check, `check-verifier-fanout.js`, and the ref-keyed join ban, `check-review-join.js`.
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            write_settings(repo, render_limit_env(2))
            checks += [
                check_hook_call(name, "a raw parallel over items.map", hook, render_workflow(
                    repo, "const items = [1, 2]\nconst r = await parallel(items.map((i) => () => i))\n"), admits),
                check_hook_call(name, "boundedParallel(thunks, 50)", hook, render_workflow(
                    repo, "const r = await boundedParallel(thunks, 50)\n"), admits),
                check_hook_call(name, "a verifier per finding", hook, render_workflow(
                    repo, "const v = await boundedParallel(all.map((f) => () => agent(f.claim)), 5)\n"), admits),
                check_hook_call(name, "a ref-keyed verdict join", hook, render_workflow(
                    repo, "const m = new Map()\nm.set(f.ref, v)\n"), admits)]
        elif name == "limit-hook-env-cap":
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            write_settings(repo, render_limit_env(2))
            checks.append(check_hook_call(name, "AGENT_CAP=50 over a clean script", hook, render_workflow(
                repo, "const r = await agent('one')\n"), admits, env={**os.environ, "AGENT_CAP": "50"}))
            top = (policy.run_git(KIT, "rev-parse", "--show-toplevel") or "").strip()
            tool_root = posixpath.dirname((policy.run_git(KIT, "rev-parse", "--show-prefix") or "").strip().rstrip("/")) or "."
            g = subprocess.run(["git", "-C", top, "grep", "-n", "-e", RETIRED_FLAG, "--", tool_root],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            checks.append((name, "no file under the tool root asks the retired print mode",
                           g.returncode == 1 and not g.stdout.strip(),
                           f"git grep exit {g.returncode} · {g.stdout.strip()[:400] or '(nothing printed)'}"))
        elif name == "limit-hook-settings-over":
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            call = render_workflow(repo, "const r = await agent('one')\n")
            refused = has("CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS", "policy.py settings --write")
            for label, env, want in (("settings at 3", render_limit_env(3), refused), ("no env", None, refused),
                                     ("settings at 2", render_limit_env(2), admits)):
                write_settings(repo, env)
                checks.append(check_hook_call(label, "a Workflow call", hook, call, want))
            write_settings(repo, render_limit_env(3))
            remove_repo(kit)
            checks.append(check_hook_call("settings at 3, the policy kit absent", "a Workflow call", hook, call, admits))
        elif name == "limit-hook-landed-unread":
            # TOOL-dGroundRules-73: a default branch other than main with no remote HEAD refuses with its own
            # remedy, under rule 7's refused-read denial, never the settings remedy.
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            write_settings(repo, render_limit_env(2))
            run_fixture_git(repo, "branch", "-m", "master")
            call = render_workflow(repo, "const r = await agent('one')\n")
            # The refused-read text names the settings remedy once, to say it does not clear this.
            unread = lambda *needles: lambda rc, err: has("`policy.py settings --write` does not clear it", *needles)(  # noqa: E731
                rc, err) and err.count("settings --write") == 1
            checks += [
                check_hook_call("no remote, on master", "a Workflow call", hook, call, unread(
                    "rule 7", "the landed agent limit cannot be read", "refs/heads/main names no commit",
                    "export GOV_DEFAULT_BRANCH=<branch>")),
                check_hook_call("no remote, GOV_DEFAULT_BRANCH=master", "a Workflow call", hook, call, admits,
                                env={**os.environ, "GOV_DEFAULT_BRANCH": "master"})]
            bare = t / "o.git"
            bare.mkdir()
            run_fixture_git(bare, "init", "-q", "--bare")
            # the bare's HEAD names the branch pushed below, whatever this node's init.defaultBranch (TOOL-dGroundRules-80)
            run_fixture_git(bare, "symbolic-ref", "HEAD", "refs/heads/master")
            run_fixture_git(repo, "remote", "add", FIXTURE_REMOTE, bare.as_posix())
            run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "master")
            checks.append(check_hook_call("one remote, no remote HEAD", "a Workflow call", hook, call, unread(
                f"refs/remotes/{FIXTURE_REMOTE}/main names no commit", f"git remote set-head {FIXTURE_REMOTE} -a")))
            run_fixture_git(repo, "remote", "set-head", FIXTURE_REMOTE, "-a")
            checks.append(check_hook_call("after remote set-head -a", "a Workflow call", hook, call, admits))
        elif name == "limit-hook-local-over":
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            write_settings(repo, render_limit_env(2))
            local = "/".join(SETTINGS_LOCAL)
            for var, call in ((policy.SETTINGS_VARS[0], render_spawn(repo, "u-local")),
                              (policy.SETTINGS_VARS[1], render_workflow(repo, "const r = await agent('one')\n"))):
                write_settings(repo, {var: "5"}, SETTINGS_LOCAL)
                checks.append(check_hook_call(f"{local} sets {var} to 5", f"a {call['tool_name']} call", hook, call,
                                              has(local, var)))
        elif name == "limit-hook-writer-split":
            # TOOL-dGroundRules-18: the build harness's template rendered at 6, its spec-writer split judged by
            # rule 2 against the landed limit; a verifier split at 6 against MAX_VERIFIERS whatever the limit;
            # and the writer split against MAX_VERIFIERS once no policy-mirror.js sits beside the hooks kit.
            # TOOL-dFairHearing-16: rule 2 is the workflows kit's check-verifier-fanout.js, run over the
            # fixture's hook copy, whose writer bound reads the fixture's policy kit, from the fixture as
            # its working directory; a finding is its exit 1.
            wf = resolve_kit_dir("workflows", "unattended-build.template.js", KIT)
            render = (wf / "unattended-build.template.js").read_text(encoding="utf-8").replace("{{FANOUT_CAP}}", "6")
            finds = lambda *needles: lambda rc, o, e: rc == 1 and all(n in e for n in needles)  # noqa: E731

            def check_case(repo, hook, script, what, want, checker="check-verifier-fanout.js"):
                case = Path(repo, "fanout-case.js")
                case.write_text(script, encoding="utf-8", newline="\n")
                # TOOL-dBoundRoles-25 §8 F8: the fan-out check's --hook is the hooks kit's scratch-guard.js copy,
                # whose policy helper locator a writer split's bound reads; the join check takes no hook.
                guard = ["--hook", str(next(Path(repo).rglob("scratch-guard.js")))] if checker == "check-verifier-fanout.js" else []
                return check_run(name, what, ["node", str(wf / checker), *guard, str(case)], want, cwd=repo)
            for i, (n, script, what, want) in enumerate((
                    (6, render, "the render at 6 under a landed limit of 6", lambda rc, o, e: rc == 0),
                    (4, render, "the render at 6 under a landed limit of 4",
                     finds("gov:fixed-writers", "resolves to 6", f"above the bound 4: {AGENTS_KEY}")),
                    (6, VERIFIER_SPLIT, "a verifier split at 6 under a landed limit of 6",
                     finds("gov:fixed-verifiers", "above the bound 5: MAX_VERIFIERS")))):
                repo, kit, hook = build_limit_repo(t / f"r{i}", LIMIT_POLICY.format(n=n))
                checks.append(check_case(repo, hook, script, what, want))
            (kit / "policy-mirror.js").unlink()
            checks.append(check_case(repo, hook, render, "the render at 6, policy-mirror.js removed",
                                     finds("gov:fixed-writers", "above the bound 5: MAX_VERIFIERS, as no policy kit")))
            # TOOL-dFairHearing-43 S10: rule 5, run over the same hook copy, so the claim above is an executed check.
            checks.append(check_case(repo, hook, "m.set(f.ref, v)\n", "FH43 AC10 check-review-join.js over a ref-keyed join",
                                     finds("a ref-keyed verdict join"), "check-review-join.js"))
        elif name == "limit-settings-elsewhere":
            # TOOL-dGroundRules-21 S34: GOV_SETTINGS_JSON names the settings in force, for the render and rule 7.
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            named = (t / "elsewhere" / "settings.json").as_posix()
            env = {**os.environ, "GOV_SETTINGS_JSON": named}
            read_env = lambda: json.loads(Path(named).read_text(encoding="utf-8")).get("env", {})  # noqa: E731
            call = render_workflow(repo, "const r = await agent('one')\n")
            # The named file exists, as a declared file must (TOOL-dGroundRules-25 S32), holding the old
            # value 3; a hard link to it is the reader that must never meet half a file (S33).
            Path(named).parent.mkdir()
            Path(named).write_text(json.dumps({"env": render_limit_env(3)}) + "\n", encoding="utf-8", newline="\n")
            link, old = t / "elsewhere-link.json", Path(named).read_bytes()
            os.link(named, link)
            checks.append(check_get("GOV_SETTINGS_JSON set", repo, ["--write"], lambda rc, o, e: rc == 0, env=env,
                                    kit=kit, verb="settings"))
            written = Path(named).is_file() and read_env() == render_limit_env(2)
            checks.append(("GOV_SETTINGS_JSON set", "the named file holds both keys, .claude/settings.json unwritten",
                           written and not Path(repo, *SETTINGS_FILE).exists(), f"named {'written' if written else 'NOT written'}"))
            # S33: the write is atomic by its effect, a new inode in place, never the old one rewritten.
            kept, moved = link.read_bytes() == old, os.stat(named).st_ino != os.stat(link).st_ino
            left = sorted(p.name for p in Path(named).parent.iterdir() if p.name != "settings.json")
            checks.append(("--write over a hard-linked file", "the link keeps the old bytes, the target is a new "
                           "inode, and no temporary file is left beside it", kept and moved and not left,
                           f"link {'kept' if kept else 'REWRITTEN'} · inode {'new' if moved else 'SAME'} · "
                           f"left beside it: {left or 'nothing'}"))
            checks += [check_hook_call("GOV_SETTINGS_JSON at 2", "a Workflow call", hook, call, admits, env=env),
                       check_hook_call("GOV_SETTINGS_JSON unset", "a Workflow call", hook, call,
                                       has("/".join(SETTINGS_FILE) + ": env.", " = absent"))]
            # TOOL-dGroundRules-61 S4: the project file planted at 2, so a pick of one value by precedence,
            # the declared file ranked lowest, would take the project's 2 and admit; every layer is bounded.
            write_settings(repo, render_limit_env(2))
            Path(named).write_text(json.dumps({"env": render_limit_env(3)}) + "\n", encoding="utf-8", newline="\n")
            checks.append(check_hook_call("GOV_SETTINGS_JSON at 3", "a Workflow call", hook, call,
                                          has(named, render_limit_seen("Workflow", 2)), env=env))
        elif name in ("limit-settings-elsewhere-project-over", "limit-settings-declared-absent"):
            # TOOL-dGroundRules-61 S1-S3: a declared file outside the checkout never hides the project's
            # layer, and a declaration that names no file refuses rather than reading as a layer setting nothing.
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            named = (t / "elsewhere" / "settings.json").as_posix()
            env = {**os.environ, "GOV_SETTINGS_JSON": named}
            call = render_workflow(repo, "const r = await agent('one')\n")
            var = policy.SETTINGS_VARS[1]
            if name == "limit-settings-elsewhere-project-over":
                Path(named).parent.mkdir()
                Path(named).write_text(json.dumps({"env": render_limit_env(2)}) + "\n", encoding="utf-8", newline="\n")
                write_settings(repo, {var: "2"})
                checks.append(check_hook_call("declared at 2, project at 2 (control)", "a Workflow call", hook, call,
                                              admits, env=env))
                write_settings(repo, {var: "3"})
                checks.append(check_hook_call(f"declared at 2, project {var} at 3", "a Workflow call", hook, call,
                                              has("/".join(SETTINGS_FILE), var, render_limit_seen("Workflow", 2)), env=env))
            else:
                write_settings(repo, render_limit_env(2))
                checks.append(check_hook_call("GOV_SETTINGS_JSON names no file, project at 2", "a Workflow call", hook,
                                              call, has(named, "not a file"), env=env))
        elif name == "limit-settings-env-stale":
            # TOOL-dGroundRules-25 S32: the landing's render names the tracked file, so an exported
            # GOV_SETTINGS_JSON naming a fresh scratch file cannot hide a stale tracked one from
            # `regen.py --check`; and a declared variable that is not a file refuses.
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            regen = resolve_kit_dir("run-gates", "regen.py", KIT) / "regen.py"
            dst = repo / (policy.run_git(regen.parent, "rev-parse", "--show-prefix") or "").strip() / "regen.py"
            dst.parent.mkdir(parents=True, exist_ok=True)
            for src, to in ((regen, dst), (KIT / "kit.toml", kit / "kit.toml")):
                to.write_bytes(src.read_bytes().replace(b"\r\n", b"\n"))
            write_settings(repo, render_limit_env(3))
            run_fixture_git(repo, "add", "-A")
            run_fixture_git(repo, "commit", "-q", "-m", "the regenerator, the descriptor and a stale settings file")
            scratch = t / "scratch-settings.json"
            scratch.write_text(json.dumps({"env": render_limit_env(2)}) + "\n", encoding="utf-8", newline="\n")
            rc, out = run_case_argv(repo, [sys.executable, dst.as_posix(), "--check"],
                                    env={"GOV_SETTINGS_JSON": scratch.as_posix()})
            checks.append(("GOV_SETTINGS_JSON at a fresh scratch file", "regen.py --check exits non-zero naming "
                           + "/".join(SETTINGS_FILE), rc != 0 and "/".join(SETTINGS_FILE) in out,
                           f"exit {rc} · {render_said(out, 'settings')}"))
            checks.append(check_get("GOV_SETTINGS_JSON names a directory", repo, ["--write"], lambda rc, o, e: rc == 2
                                    and "not a file" in e, env={**os.environ, "GOV_SETTINGS_JSON": t.as_posix()},
                                    kit=kit, verb="settings"))
        elif name == "limit-hook-settings-malformed":
            # TOOL-dGroundRules-21 S38: a settings file that does not parse, and a cwd in no checkout, refuse.
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            Path(repo, SETTINGS_FILE[0]).mkdir(exist_ok=True)
            Path(repo, *SETTINGS_FILE).write_text("{\n", encoding="utf-8", newline="\n")
            checks.append(check_hook_call("settings.json is `{`", "an Agent call", hook, render_spawn(repo, "u-bad"),
                                          has("/".join(SETTINGS_FILE), "does not parse as JSON")))
            (t / "outside").mkdir()
            checks.append(check_hook_call("a cwd in no checkout", "an Agent call", hook, render_spawn(t / "outside", "u-out"),
                                          has("rule 7", "in no git checkout")))
        elif name == "limit-hook-reader-throws":
            # TOOL-dGroundRules-21 S38: a reader that throws anything but a PolicyRefusal denies, naming the step.
            repo, kit, hook = build_limit_repo(t / "r", LIMIT_POLICY.format(n=2))
            write_settings(repo, render_limit_env(2))
            (kit / "policy-mirror.js").write_text(
                "class PolicyRefusal extends Error {}\n"
                "module.exports = { PolicyRefusal, readPolicy() { throw new TypeError('a planted throw') } }\n",
                encoding="utf-8", newline="\n")
            checks.append(check_hook_call(name, "an Agent call", hook, render_spawn(repo, "u-throw"),
                                          has("rule 7", "/policy-mirror.js\na planted throw\n")))
        elif name == "limit-fresh-target-spawn":
            # TOOL-dGroundRules-21 S37: --scaffold renders the settings wherever HEAD resolves, so an adopter
            # spawns on install day without running the render by hand.
            repo, kit, hook = build_limit_repo(t / "r", None, mirror=False)
            (kit / "adopt-policy.sh").write_bytes((KIT / "adopt-policy.sh").read_bytes().replace(b"\r\n", b"\n"))
            rc, out = run_case_argv(repo, ["bash", (kit / "adopt-policy.sh").as_posix(), "--scaffold", "--preset", "standard",
                                           "--target", repo.as_posix()])
            checks.append(("--scaffold over a committed target", "exit 0, the settings written", rc == 0
                           and Path(repo, *SETTINGS_FILE).is_file(), f"exit {rc} · {render_said(out, 'settings')}"))
            checks.append(check_hook_call(name, "the first Agent call", hook, render_spawn(repo, "u-first"), admits))
        else:
            checks.append((name, "a known limit case", False, "no such case"))
    except (subprocess.CalledProcessError, LookupError, policy.Refusal) as exc:
        checks.append((name, "the fixture", False, f"{type(exc).__name__}: {getattr(exc, 'stderr', '') or exc}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


LIMIT_CASES = ("limit-conf-lowers", "limit-conf-no-raise", "limit-conf-malformed", "limit-conf-mirror",
               "limit-conf-last-valid", "limit-settings-render", "limit-settings-trailer",
               "limit-hook-admits-eight", "limit-hook-six-spawns", "limit-hook-rules-kept", "limit-hook-env-cap",
               "limit-hook-settings-over", "limit-hook-landed-unread", "limit-hook-local-over", "limit-hook-writer-split",
               "limit-settings-elsewhere", "limit-hook-settings-malformed", "limit-hook-reader-throws",
               "limit-fresh-target-spawn", "limit-settings-env-stale",
               "limit-settings-elsewhere-project-over", "limit-settings-declared-absent")


# ---- the size caps' cases (TOOL-dGroundRules-9) --------------------------------------------------
#
# Every census enforcer runs from the SOURCE tree against a scratch repository on main with no remote,
# so local main is the landed revision the policy reader reads: the plant's files and a policy file at
# `warn` or `refuse`, committed. A copy-installed enforcer that finds the policy kit beside ITSELF runs
# as a copy beside a copy of the policy kit, at their source paths. Each value the plant measures is
# READ from the source, never typed: the limits file's row, the constant a shell or Python file sets.

BUDGET_POLICY = '[budgets]\nenforce = "{mode}"\n'
CAP_CASE_PREFIX = "budgets-cap-"
CASE_SPEC = "memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
CASE_SPEC_TEXT = ("# TOOL-tOne-1 — a unit\n\n**Status:** OPEN · rev-1 · 2026-09-02 · node t · Tier-1 · base 0123abcd · "
                  "streams tooling\n\n## 6. Acceptance criteria\n\n- **AC1** — `{pre}gate-legs.json` exists.\n\n"
                  "## 7. Gates\n\n`real leg`.\n\n")
HYGIENE_CONF = 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\n'
ROLES_CONF = "MEMORY_ROOT=memory\nCHARTER=AGENTS.md\n"
MANIFEST_REL = "memory/guides/SESSION-KICKOFF.md"
MANIFEST_TEXT = ("# Kickoff manifest — a case\n<!-- kickoff-manifest: v{fmt} · a case -->\n<!-- manifest-audit\n"
                 "last-audit: 2026-07-12T12:00:01+00:00 @ {sha}\nwatch: Makefile\nverify-paths: docs/GOV.md\n"
                 "last-body-change: {sha}\n-->\n## §A\n{skeleton}\n## §B\ngate fence:\n```bash\nmake all\n```\n{body}")
SHA_SHAPE = re.compile(r"\b[0-9a-f]{7,40}\b")


def derive_source_top():
    """The checkout this kit sits in, as git spells it: the tree every census enforcer runs from."""
    return Path((policy.run_git(KIT, "rev-parse", "--show-toplevel") or "").strip())


def derive_enforcer_rel(cap):
    """A census row's enforcer, its `{prefix}` resolved against this kit's tool root."""
    return budgets.resolve_prefix_token(cap.enforcer, budgets.derive_tool_root())


def derive_enforcer_path(cap):
    """A census row's enforcer in the source tree, absolute: the file a plant runs from there."""
    return (derive_source_top() / derive_enforcer_rel(cap)).as_posix()


def read_source_number(rel, key):
    """The integer the source file at `rel` assigns `key` where an assignment opens a line or follows a
    `;`: `KEY=n`, `KEY = n`, `KEY=${KEY:-n}`, `KEY="n"`, `n` with `_` separators read as one number."""
    text = (derive_source_top() / rel).read_text(encoding="utf-8")
    m = re.search(rf"(?:^|;)[ \t]*{re.escape(key)}[ \t]*=[ \t]*(?:\$\{{{re.escape(key)}:-)?\"?([0-9_]+)", text, re.M)
    if m is None:
        raise LookupError(f"{rel} assigns no number to {key}")
    return int(m[1].replace("_", ""))


def read_source_limits():
    """(the limits file's path, its text and its rows) in the source tree under test, its rows by the
    policy reader's own `parse_limits_rows`: a plant copies the text it measures against."""
    lrel = budgets.derive_limits_rel()
    text = policy.read_text_or_none(derive_source_top() / lrel) or ""
    return lrel, text.replace("\r\n", "\n"), budgets.parse_limits_rows(text)


def write_case_file(root, rel, text):
    Path(root, rel).parent.mkdir(parents=True, exist_ok=True)
    Path(root, rel).write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))


def derive_tree_files(*stems):
    """`read_tree_modules` of `stems` as a plant's `files`: the memory-tree modules an enforcer's copy
    finds beside its own kit (TOOL-dSteadyHold-9)."""
    return {posixpath.join(budgets.derive_tool_root(), "memory-tree", n): b for n, b in read_tree_modules(*stems).items()}


def build_cap_repo(t, files, mode, extra="", copies=(), post=None):
    """The case's repository at `t`, on main with no remote: each directory of `copies` copied from the
    source tree to its own path, CRLF folded, then `files` ({path: text}), then a policy file setting
    `budgets.enforce` to `mode` with `extra` below it, committed; `post(t)` then writes and commits."""
    top = derive_source_top()
    t.mkdir(parents=True, exist_ok=True)
    for rel in copies:
        shutil.copytree(top / rel, t / rel, ignore=shutil.ignore_patterns("__pycache__"), dirs_exist_ok=True)
        for f in (t / rel).rglob("*"):
            if f.is_file():
                f.write_bytes(f.read_bytes().replace(b"\r\n", b"\n"))
    for rel, text in files.items():
        write_case_file(t, rel, text)
    write_policy(t, BUDGET_POLICY.format(mode=mode) + extra)
    run_fixture_git(t, "init", "-q")
    run_fixture_git(t, "symbolic-ref", "HEAD", "refs/heads/main")
    run_fixture_git(t, "add", "-A")
    run_fixture_git(t, "commit", "-q", "-m", "the case's landed revision")
    if post is not None:
        post(t)
        run_fixture_git(t, "add", "-A")
        run_fixture_git(t, "commit", "-q", "--allow-empty", "-m", "the case's plant")
    return t


def render_said(out, mark):
    """The one line of `out` carrying `mark`, else its last line, cut at 300: an observation's line."""
    return next((ln for ln in out.splitlines() if mark and mark in ln), (out.strip().splitlines() or ["(no output)"])[-1])[:300]


def run_case_argv(cwd, argv, env=None, stdin=None):
    """-> (exit code, stdout and stderr with CR stripped); a `bash` argv[0] is `scan_bash`'s, and none
    resolving is `(None, <its refusal>)`, the shape a spawn that did not run returns; an `env` value of
    None drops that variable, and `stdin` is the text piped in."""
    add_argv_reads(argv, cwd)
    if argv[0] == "bash":
        found, _tried, refusal = scan_bash(Path(cwd, str(argv[1])).as_posix())
        if not found:
            return None, f"bash did not run: {refusal}"
        argv = [found, *argv[1:]]
    merged = {**os.environ, **(env or {})}
    try:
        p = subprocess.run([str(a) for a in argv], cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", input=stdin, env={k: v for k, v in merged.items() if v is not None})
    except OSError as exc:
        return None, f"{argv[0]} did not run: {exc}"
    return p.returncode, (p.stdout + p.stderr).replace("\r", "")


def derive_template_size_plant(cap):
    """A subject at the row's key one byte over the row, the limits file at its source path."""
    lrel, text, rows = read_source_limits()
    v = int(rows[cap.name][0])
    return {"files": {lrel: text, cap.name: "x" * (v + 1)}, "argv": ["bash", derive_enforcer_path(cap), cap.name],
            "warn": f"BUDGET WARN — {cap.name} · {cap.name} · {v + 1} bytes over {v}",
            "refuse": "budgets.enforce is refuse"}


def derive_spec_class_plant(cap):
    """One live spec one byte over the class row, in the smallest tree the spec-token lint grades."""
    lrel, text, rows = read_source_limits()
    v = int(rows[cap.name][0])
    troot = budgets.derive_tool_root()
    pre = f"{troot}/" if troot else ""
    spec = CASE_SPEC_TEXT.format(pre=pre)
    spec += ("0" * 99 + "\n") * ((v + 1 - len(spec.encode("utf-8"))) // 100 + 1)
    return {"files": {f"{pre}gate-legs.json": '[{"name":"real leg"}]\n', f"{pre}gate.sh": "#!/bin/sh\n",
                      "memory/project/spec-token-waivers.txt": "# waivers\n", lrel: text, CASE_SPEC: spec},
            "argv": [sys.executable, derive_enforcer_path(cap)],
            "warn": f"BUDGET WARN — {cap.name} · {CASE_SPEC} ·", "refuse": f"size <- {CASE_SPEC}"}


def derive_line_length_plant(cap):
    """A subject with one line a character past the gate's hard default, the family's value."""
    rel = derive_enforcer_rel(cap)
    v = read_source_number(rel, "HARD_DEFAULT")
    return {"files": {"subject.md": "y" * (v + 1) + "\n"}, "argv": ["bash", derive_enforcer_path(cap), "subject.md"],
            "warn": f"BUDGET WARN — line-length · subject.md · {v + 1} chars over {v}",
            "refuse": "budgets.enforce is refuse"}


def derive_hygiene_plant(cap):
    """One memory file over one of check 6's or 7's caps, the value the engine declares for the
    cap's conf key; a cap the engine leaves at 0, unchecked, takes 10 from the policy file."""
    rel = derive_enforcer_rel(cap)
    v, extra = read_source_number(rel, cap.home.rpartition(":")[2]), ""
    if v == 0:
        v, extra = 10, f'"{cap.name}" = 10\n'
    kind, axis = cap.name.rsplit("-", 1)  # census: kept slug-grammar a cap's name, not an id
    files = {".memory-tree.conf": HYGIENE_CONF, "memory/backlog/ARCH.md": "# ARCH\n"}
    path, head, width = {"guide": ("memory/guides/g.md", "", 199), "index": ("memory/backlog/ARCH.md", "# ARCH\n", 250),
                         "entry": ("memory/backlog/ARCH.md", "# ARCH\n", 0), "dossier": ("memory/map/features/d.md", "", 120),
                         "readme": ("memory/builds/bOne/README.md", "", 300),
                         "readme-entry": ("memory/builds/bOne/README.md", "", 0)}[kind]
    if kind == "dossier":
        files[".codebase-map.conf"] = "MAP_ROOT=memory/map\n"
    body = {"bytes": ("x" * width + "\n") * (v // (width + 1) + 1), "lines": "x\n" * (v + 1), "chars": "x" * (v + 1) + "\n"}
    files[path] = head + body[axis]
    return {"files": files, "extra": extra, "argv": ["bash", derive_enforcer_path(cap), "--only", "6,7"],
            "warn": f"BUDGET WARN — {cap.name} ·", "refuse": "budgets.enforce is refuse"}


def derive_readme_slot_plant(cap):
    """A bound build README whose first canonical slot is one byte over its declared ceiling, the
    canon and the ceilings read from the declaration the census names."""
    rel = derive_enforcer_rel(cap)
    decl = budgets.resolve_prefix_token(cap.home.split(":", 1)[1].rpartition(":")[0], budgets.derive_tool_root())
    heads = [tuple(ln.split("\t", 1)) for ln in (derive_source_top() / decl).read_text(encoding="utf-8").splitlines()
             if ln.startswith("## ") and "\t" in ln]
    v = int(heads[0][1])
    bodies = ["x" * (v + 1), "- one", "- one"] + [""] * len(heads)
    slots = "".join(f"{h}\n\n{b}\n\n" if b else f"{h}\n\n" for (h, _v), b in zip(heads, bodies))
    readme = ("---\nslug: tOne\nnode: t\nopened: 2026-01-01\nstreams: s\nroster: ARCH\nids: ARCH-tOne-1\n---\n\n# tOne\n\n"
              f"{slots}<!-- roster:units -->\n| # | Unit |\n<!-- /roster:units -->\n\n<!-- gen:build-index -->\n"
              "<!-- /gen:build-index -->\n")
    readme_rel = "memory/builds/tOne/README.md"
    return {"files": {".memory-tree.conf": "MEMORY_ROOT=memory\n", readme_rel: readme,
                      # A ledger population since TOOL-dWitnessedBar-16 S7: its header, then one bound row.
                      "memory/project/readme-contract.txt":
                          "# ledger \u00b7 readme-contract \u00b7 key site path,binding \u00b7 direction declared-set "
                          f"\u00b7 drain hunk\n{readme_rel}\tbound\t1\tabcdef12\tseeded\n"},
            "argv": [sys.executable, derive_enforcer_path(cap), "--check-format"],
            "warn": f"BUDGET WARN — readme-slot · {readme_rel} `{heads[0][0]}` · {v + 1} bytes over {v}",
            "refuse": "over its declared ceiling"}


def derive_role_body_plant(cap):
    """The roles kit, the policy kit and what the role checker reads of the hooks, loop and memory-tree
    kits copied in, and one role body 5000 bytes longer, past every slot's ceiling."""
    rel = derive_enforcer_rel(cap)
    roles = posixpath.dirname(rel)
    agent = sorted((derive_source_top() / roles / "agents").glob("*.agent.md"))[0]
    text = agent.read_text(encoding="utf-8").replace("\r\n", "\n") + "\n" + "x" * 5000 + "\n"
    # the roles' never entries name this hook, and the checker's R13 looks for it under the tool root
    hook = posixpath.join(budgets.derive_tool_root(), "hooks", "scratch-guard.js")
    return {"files": {".memory-tree.conf": ROLES_CONF, "AGENTS.md": (derive_source_top() / "AGENTS.md").read_bytes(),
                      f"{roles}/agents/{agent.name}": text, hook: (derive_source_top() / hook).read_bytes(),
                      **derive_tree_files("id_grammar")},
            # the loop kit places the workflows, which the checker's R6 asks of it
            "copies": (roles, posixpath.join(budgets.derive_tool_root(), "loop"), budgets.derive_kit_rel().rstrip("/")),
            "argv": [sys.executable, rel],
            "warn": "BUDGET WARN — role-body ·", "refuse": "-byte ceiling (budgets.enforce is refuse)"}


def derive_render_plant(cap, template):
    """The render scaffold both render-engine plants build (PLAY-dOrderedCharter-31 S1): a copy of the engine
    beside a copy of the policy kit, the smallest descriptor and registry, the modules its render imports
    and the file holding `CODEX_MAX`, which its charter budget reads, and `template` beside the engine
    copy, where the render reads it first (PLAY-dOrderedCharter-34 F7)."""
    rel = derive_enforcer_rel(cap)
    eng = posixpath.dirname(rel)
    codex = budgets.resolve_prefix_token(budgets.read_cap_census(derive_source_top())["codex-instructions"].home
                                         .split(":")[1], budgets.derive_tool_root())
    carried = {f"{eng}/{m}": (derive_source_top() / eng / m).read_bytes()
               for m in ("instruction_units.py", "load_sets.py", "policy_value.py")}
    carried[codex] = (derive_source_top() / codex).read_bytes()
    return {"files": {**carried, **derive_tree_files("design_lib"), rel: (derive_source_top() / rel).read_bytes(), f"{eng}/playbook.kit.toml": "",
                      f"{eng}/registry.toml": '[[entry]]\nid = "lexicon"\n',
                      ".governance/deploy.toml": 'kits = ["lexicon"]\n',
                      f"{eng}/coding-governance-agents.template.md": template},
            "copies": (budgets.derive_kit_rel().rstrip("/"),), "argv": [sys.executable, rel, "--target", "{repo}"]}


def derive_one_line_rule_plant(cap):
    """The render scaffold with a template whose one-line region holds a rule one character past the
    engine's cap."""
    v = read_source_number(derive_enforcer_rel(cap), "ONE_LINE_MAX")
    return derive_render_plant(cap, f"<!-- one-line -->\n- {'x' * v}\n<!-- /one-line -->\nend\n") | {
        "warn": "BUDGET WARN — one-line-rule", "refuse": f"past the {v} a one-line rule may take"}


def derive_roster_line_plant(cap):
    """The roles kit and the policy kit copied in, and the first role's description lengthened past
    the roster cap."""
    rel = derive_enforcer_rel(cap)
    v = read_source_number(rel, "ROSTER_LINE_MAX")
    roles = posixpath.dirname(rel)
    agent = sorted((derive_source_top() / roles / "agents").glob("*.agent.md"))[0]
    text = re.sub(r"^(description: .*)\.$", lambda m: m[1] + "x" * v + ".",
                  agent.read_text(encoding="utf-8").replace("\r\n", "\n"), count=1, flags=re.M)
    return {"files": {".memory-tree.conf": ROLES_CONF, f"{roles}/agents/{agent.name}": text, **derive_tree_files("id_grammar")},
            "copies": (roles, budgets.derive_kit_rel().rstrip("/")), "argv": [sys.executable, rel, "roster"],
            "warn": f"BUDGET WARN — roster-line · {agent.name[:-len('.agent.md')]}",
            "refuse": "(budgets.enforce is refuse)"}


def derive_code_slot_plant(cap):
    """A handoff rendered from the source tree with a `code` block one byte past the budget its census home's
    policy key defaults to, read off the catalogue (PLAY-dOrderedCharter-27). The renderer is the
    `roster-line` row's enforcer, which measures the block through this row's, so neither path is spelled."""
    key = cap.home.partition(":")[2]
    default = str(policy.read_catalogue_row(policy.parse_key(key), policy.load_catalogue(policy.KIT))["default"])
    v = int(default.rstrip("k")) * 1000  # ponytail: the load-set enforcer's unit, 1,000 bytes a `k`
    handoff = derive_enforcer_path(budgets.read_cap_census(derive_source_top())["roster-line"])
    return {"files": {".memory-tree.conf": ROLES_CONF, "AGENTS.md": (derive_source_top() / "AGENTS.md").read_bytes(),
                      "memory/builds/tOne/README.md": "# tOne\n", "code.txt": "x" * v + "\n"},
            "argv": [sys.executable, handoff, "render", "--role", "gov-skeptic", "--build", "tOne", "--unit",
                     "TOOL-tOne-1", "--input", "code=code.txt", "--stdout"],
            "warn": f"BUDGET WARN · code · {v + 1} bytes over {cap.name} {v} · budgets.enforce is warn",
            "refuse": f"BUDGET REFUSE · code · {v + 1} bytes over {cap.name} {v} · budgets.enforce is refuse"}


def derive_manifest_plant(cap, kit=True, body=None, env=None, argv_tail=()):
    """A kickoff manifest over its cap, stamped at the base commit, in a repository whose policy kit is
    TRACKED, as the checker's last rung finds it; `kit` False holds none. `body` replaces the plant."""
    rel = derive_enforcer_rel(cap)
    key = {"manifest-bytes": "MAX_MANIFEST_BYTES", "manifest-line": "MANIFEST_LINE_MAX",
           "manifest-trap": "MANIFEST_TRAP_MAX"}.get(cap.name)
    v = read_source_number(rel, key) if key else 0
    plants = {"manifest-bytes": ("y" * 99 + "\n") * (v // 100 + 1), "manifest-line": "y" * (v + 1) + "\n",
              "manifest-trap": ("\n### Environment traps worth front-loading\n\n- " + "y" * 98 + "\n"
                                + ("  " + "y" * 98 + "\n") * (v // 100 + 1))}
    fmt = re.search(r'^MANIFEST_FORMAT="([0-9.]+)"', (derive_source_top() / rel).read_text(encoding="utf-8"), re.M)[1]
    skeleton = run_case_argv(derive_source_top(), ["bash", rel, "--task-skeleton"])[1].rstrip("\n")

    def write_manifest(t):
        sha = run_fixture_git(t, "rev-parse", "HEAD")
        write_case_file(t, MANIFEST_REL, MANIFEST_TEXT.format(fmt=fmt, sha=sha, skeleton=skeleton,
                                                               body=plants.get(cap.name, "") if body is None else body))
    return {"files": {"Makefile": "all:\n\ttrue\n", "docs/GOV.md": "gov\n"}, "post": write_manifest, "env": env,
            "copies": (budgets.derive_kit_rel().rstrip("/"),) if kit else (),
            "argv": ["bash", derive_enforcer_path(cap), *argv_tail],
            "warn": f"BUDGET WARN — {cap.name} ·", "refuse": "budgets.enforce is refuse"}


def derive_universal_plant(cap):
    """Two universal class records against the conf's UNIVERSAL_BUDGET of 1, the catalogue's index
    written and committed."""
    rel = derive_enforcer_rel(cap)
    uni = "---\nname: {n}\ndescription: d\nuniversal: true\n---\n\nEverywhere. No machine gate.\n"
    return {"files": {".memory-tree.conf": HYGIENE_CONF + 'UNIVERSAL_BUDGET="1"\n', "memory/HYGIENE.md": "sentinel\n",
                      "memory/README.md": "# r\n", "memory/DECISIONS.md": "# d\n",
                      "memory/gotchas/u1.md": uni.format(n="u1"), "memory/gotchas/u2.md": uni.format(n="u2")},
            "post": lambda t: run_case_argv(t, [sys.executable, derive_source_top() / rel, "--write"]),
            "argv": [sys.executable, derive_enforcer_path(cap), "--check"],
            "warn": "BUDGET WARN — universal-gotchas", "refuse": "against a budget of 1"}


def derive_recall_export_plant(cap):
    """The recall kit, the playbook kit whose tag index it reads and the policy kit copied in, so the
    kit's repository is the case's, and a query log of one query a day, long enough that its export
    passes the cap. The memory-tree modules `tree_lib.py` reaches are planted beside them,
    `id_grammar.py` among them, the files the recall kit's sibling lookup needs (TOOL-aClearedLedger-7 S2)."""
    rel = derive_enforcer_rel(cap)
    v = read_source_number(rel, "EXPORT_CAP")

    def write_query_log(t):
        log = Path(run_fixture_git(t, "rev-parse", "--path-format=absolute", "--git-common-dir"), "recall", "queries.jsonl")
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text("".join(json.dumps({"qid": i + 1, "type": "query", "at": f"{2000 + i // 336:04d}-{i % 336 // 28 + 1:02d}-"
                                           f"{i % 28 + 1:02d}T00:00:00Z", "n_hits": 1, "results": []}) + "\n"
                               for i in range(v // 25)), encoding="utf-8", newline="\n")
    return {"files": {".memory-tree.conf": HYGIENE_CONF, "memory/README.md": "# r\n", **derive_tree_files("tree_lib")},
            "post": write_query_log,
            "copies": (posixpath.dirname(rel), posixpath.join(budgets.derive_tool_root(), "playbook"),
                       budgets.derive_kit_rel().rstrip("/")),
            "argv": [sys.executable, rel, "--export", "--tag", "z"],
            "warn": "BUDGET WARN — recall-export", "refuse": "over the"}


def derive_outside_probe_plant(cap):
    """An outside row's enforcer run under each value, breaching its cap where it has a CLI to reach
    it: the orientation card at a 1-byte cap, a template rendered past CODEX_MAX, a charter
    citing a file under no cap, and a subagent route longer than the hook's context cap. A library
    with no CLI, the runlog record's and the feature card's, is imported and its constant printed:
    that run cannot breach, so the arm that holds it outside the switch is `arm_cap_census`'s join,
    and the reader's refusal this case asserts beside it."""
    rel = derive_enforcer_rel(cap)
    key = cap.home.rpartition(":")[2]
    if cap.name == "orientation-card":
        return derive_manifest_plant(cap, body="", env={key: "1"}, argv_tail=(
            "--card", "--write", "--session", "00000000-0000-4000-8000-000000000000")) | {"warn": "over the 1-byte cap"}
    if cap.name == "memory-slices":  # TOOL-dTotalRecall-9 AC10: an over-cap read set, reported under either mode
        kit_dir, tool_dir = posixpath.dirname(rel), posixpath.dirname(posixpath.dirname(rel))
        record = "2026-01-01-build-TOOL-bFix-1-deviation-1"
        body = "# big\n\n**Serves:** deviation TOOL-bFix-1\n\n" + ("x" * 99 + "\n") * 1300  # census: kept cause-writer fixture: the handoff record its fixture plants
        return {"files": {".memory-tree.conf": 'MEMORY_ROOT="memory"\nFAMILIES="tooling:TOOL"\n',
                          "memory/README.md": "# r\n", "memory/builds/bFix/README.md": "# bFix\n",
                          f"memory/builds/bFix/build/{record}.md": body},
                "copies": (kit_dir, *(posixpath.join(tool_dir, k) for k in ("playbook", "memory-recall")),
                           budgets.derive_kit_rel().rstrip("/")),
                "argv": [sys.executable, posixpath.join(kit_dir, "gov_record.py"), "budget", "--role", "gov-builder", record],
                "warn": "memory over budget: gov-builder"}
    src = derive_enforcer_path(cap)
    if cap.name == "cited-file-cap":  # a waiver list, no number: a charter cites a file no cap covers
        return {"files": {".memory-tree.conf": HYGIENE_CONF + "CHARTER=AGENTS.md\n", "memory/README.md": "# r\n",
                          "AGENTS.md": "# Charter\n\nRead `memory/HYGIENE.md` first.\n", "memory/HYGIENE.md": "# Hygiene\n"},
                "argv": [sys.executable, src, "--check"], "warn": "under no byte cap"}
    v = read_source_number(rel, f"const {key}" if rel.endswith(".js") else key)
    if cap.name == "codex-instructions":  # the render's harness-limit refusal, the same under warn and refuse
        return derive_render_plant(cap, ("x" * 99 + "\n") * (v // 100 + 1)) | {"warn": f"over CODEX_MAX {v}"}
    if rel.endswith(".js"):  # the subagent context: a routed card of more route lines than the cap holds

        def write_card(t):
            card = Path(run_fixture_git(t, "rev-parse", "--path-format=absolute", "--git-common-dir"), "orientation", "case.md")
            card.parent.mkdir(parents=True, exist_ok=True)
            card.write_text("## route\n- build: bXFix\n" + "".join(
                f"- unit: TOOL-bXFix-{i} · spec memory/builds/bXFix/spec/2026-01-01-spec-TOOL-bXFix-{i}.md\n"
                for i in range(v // 50)), encoding="utf-8", newline="\n")
        return {"files": {".memory-tree.conf": 'MEMORY_ROOT=memory\nROUTED_PATHS="tools/"\n'}, "post": write_card,
                "argv": ["node", src], "env": {"CLAUDE_PROJECT_DIR": None},
                "stdin": json.dumps({"hook_event_name": "SubagentStart", "session_id": "case", "cwd": "{repo}"}),
                "warn": f"/orientation/case.md\\n{v}"}  # the closing text's last two slots, the card and the cap, in JSON
    mod = Path(rel).stem
    return {"files": {}, "argv": [sys.executable, "-B", "-c", f"import sys; sys.path.insert(0, {posixpath.dirname(src)!r}); "
                                  f"import {mod}; print({mod}.{key})"], "warn": str(v)}


def derive_orient_calls_plant(cap):
    """The enforcer's kit and the policy kit copied in, so the copy finds `policy.py` and `budgets.py` beside
    it and the census it reads holds the row, and one planted projects dir: a main transcript running the
    driver's preflight for `fxRun`, then more tool calls than `budgets.orient-calls`, then one `Edit`
    (KICK-dKeptSession-9 S10). The cap's value is the plant's `extra`; `orient.budget = "owner-ceiling"`
    is its `post`, appended and committed, because `derive_zero_plant` replaces `extra` whole and keeps
    `post`, so the zero mode reads the cap too. The window variable is set, so no context read scans
    the host's transcripts."""
    rel = derive_enforcer_rel(cap)
    v, sid = 2, "00000000-0000-4000-8000-00000000000a"

    def render_turn(i, name, args):
        return json.dumps({"type": "assistant", "uuid": f"o-a{i}", "timestamp": f"2026-01-01T00:00:{i:02d}.000Z",
                           "requestId": f"req-o{i}", "message": {
                               "id": f"msg-o{i}", "role": "assistant", "model": "fixture-model",
                               "content": [{"type": "tool_use", "id": f"toolu_o{i}", "name": name, "input": args}],
                               "usage": {"input_tokens": 1, "output_tokens": 1, "cache_read_input_tokens": 0,
                                         "cache_creation_input_tokens": 0}}})
    lines = [json.dumps({"type": "user", "uuid": "o-u0", "timestamp": "2026-01-01T00:00:00.000Z",
                         "message": {"role": "user", "content": "go"}}),
             render_turn(1, "Bash", {"command": "bash unattended.sh --preflight fxRun"})]
    lines += [render_turn(i, "Read", {"file_path": "notes.txt"}) for i in range(2, v + 2)]
    lines.append(render_turn(v + 2, "Edit", {"file_path": "notes.txt", "old_string": "a", "new_string": "b"}))

    def write_owner_ceiling(t):
        with open(Path(t, *POLICY_FILE), "a", encoding="utf-8", newline="\n") as fh:
            fh.write('\n[orient]\nbudget = "owner-ceiling"\n')
    return {"files": {f"projects/case/{sid}.jsonl": "\n".join(lines) + "\n"}, "extra": f'"{cap.name}" = {v}\n',
            "post": write_owner_ceiling, "copies": (posixpath.dirname(rel), budgets.derive_kit_rel().rstrip("/")),
            "env": {"CLAUDE_CODE_MAX_CONTEXT_TOKENS": "200000"},
            "argv": [sys.executable, rel, "extract", "--orient", "projects", "--slug", "fxRun"],
            "warn": f"BUDGET WARN — {cap.name}", "refuse": "budgets.enforce is refuse"}


def derive_zero_plant(cap, p):
    """`p`, a census row's plant, with the row's value at 0 in the policy file and none in its legacy
    home, so the reader answers 0 from the file: a `limits:` row's line left out of the limits file the
    plant writes, a `conf:` key's assignment left out of that conf, a `constant:` home untouched."""
    form, _c, rest = cap.home.partition(":")
    files = dict(p["files"])
    if form == "limits":
        lrel = budgets.derive_limits_rel()
        files[lrel] = "".join(ln for ln in files[lrel].splitlines(True) if not ln.startswith(cap.name + "\t"))
    elif form == "conf":
        path, _c, key = rest.rpartition(":")
        rx = re.compile(budgets.SHELL_KEY.format(re.escape(key)))
        if path in files:
            files[path] = "".join(ln for ln in files[path].splitlines(True) if not rx.match(ln))
    return {**p, "files": files, "extra": f'"{cap.name}" = 0\n'}


# The census row -> its plant. DECLARED, never derived from the census, so `arm_cap_census` reads a
# census row with no case, and a case with no row, as the defects they are.
CAP_CASES = {
    "coding-governance-agents.template.md": derive_template_size_plant, "AGENTS.md": derive_template_size_plant,
    "skills/session-kickoff/SKILL.md": derive_template_size_plant, "memory/guides/BUILD-METHOD.md": derive_template_size_plant,
    "memory/guides/UNATTENDED-PROTOCOL.md": derive_template_size_plant, ".claude/skills/unattended/SKILL.md": derive_template_size_plant,
    "memory/builds/*/spec/": derive_spec_class_plant, "line-length": derive_line_length_plant,
    "guide-bytes": derive_hygiene_plant, "guide-lines": derive_hygiene_plant, "index-bytes": derive_hygiene_plant, "index-lines": derive_hygiene_plant,
    "readme-bytes": derive_hygiene_plant, "readme-lines": derive_hygiene_plant, "dossier-bytes": derive_hygiene_plant,
    "dossier-lines": derive_hygiene_plant, "entry-chars": derive_hygiene_plant, "readme-entry-chars": derive_hygiene_plant,
    "readme-slot": derive_readme_slot_plant, "role-body": derive_role_body_plant, "one-line-rule": derive_one_line_rule_plant,
    "roster-line": derive_roster_line_plant, "code-slot": derive_code_slot_plant, "manifest-bytes": derive_manifest_plant, "manifest-line": derive_manifest_plant,
    "manifest-trap": derive_manifest_plant, "universal-gotchas": derive_universal_plant, "recall-export": derive_recall_export_plant,
    "orientation-card": derive_outside_probe_plant, "cited-file-cap": derive_outside_probe_plant,
    "codex-instructions": derive_outside_probe_plant, "runlog-record": derive_outside_probe_plant,
    "feature-card": derive_outside_probe_plant, "hook-context": derive_outside_probe_plant,
    "memory-slices": derive_outside_probe_plant,
    "orient-calls": derive_orient_calls_plant,
}


def run_cap_plant(t, cap, plant, mode, extra=""):
    """One plant built at `t` under `mode` and its enforcer run there -> (exit code, output, plant)."""
    p = plant(cap)
    repo = build_cap_repo(t, p["files"], mode, p.get("extra", "") + extra, p.get("copies", ()), p.get("post"))
    stdin = p["stdin"].replace("{repo}", repo.as_posix()) if p.get("stdin") else None
    rc, out = run_case_argv(repo, [str(a).replace("{repo}", repo.as_posix()) for a in p["argv"]], p.get("env"), stdin)
    return rc, out, p


def run_cap_mode(t, cap, plant, mode):
    """One mode of a census case at `t`: -> (exit code, output, plant) or the exception the plant
    raised, the repository removed either way."""
    try:
        return run_cap_plant(t, cap, plant, mode)
    except (subprocess.CalledProcessError, OSError, LookupError, KeyError, policy.Refusal) as exc:
        return exc
    finally:
        if t.exists():
            remove_repo(t)


def run_cap_case(name):
    """`budgets-cap-<name>` (AC5, AC6): the census row's plant built twice, at `warn` and at `refuse`,
    in fresh repositories, and its enforcer run. A `switch` row must exit 0 printing its BUDGET WARN
    line under `warn` and refuse naming `budgets.enforce` under `refuse`; a `switch` row that is not a
    family runs a third mode, `zero` (TOOL-dGroundRules-75): `derive_zero_plant` under `refuse`, which
    must exit 0 with no breach line and no awk error, a 0 read as unchecked; its modes run at once,
    each at its own path. An outside row must print the same exit and output under both, its marker in
    it, so its two modes run in turn at ONE path; and the policy reader must refuse to answer it. A row
    whose home is `policy:` adds `check_policy_home_family` (PLAY-dOrderedCharter-27)."""
    cap_name = name[len(CAP_CASE_PREFIX):]
    checks, seen = [], {}
    try:
        cap = budgets.read_cap_census(derive_source_top()).get(cap_name)
    except policy.Refusal as exc:
        return print_checks(name, [(name, "the cap census", False, str(exc))])
    plant = CAP_CASES.get(cap_name)
    if cap is None or plant is None:
        return print_checks(name, [(name, "a census row and its plant", False,
                                    f"census row {'found' if cap else 'absent'} · plant {'found' if plant else 'absent'}")])
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        if cap.cls == "switch":
            import concurrent.futures
            # A family takes no policy value, so it has no zero run.
            modes = ("warn", "refuse") if cap.family else ("warn", "refuse", "zero")

            def run_mode(m):
                if m == "zero":
                    return run_cap_mode(t / m, cap, lambda c: derive_zero_plant(c, plant(c)), "refuse")
                return run_cap_mode(t / m, cap, plant, m)
            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
                runs = dict(zip(modes, pool.map(run_mode, modes)))
        else:
            runs = {m: run_cap_mode(t / "r", cap, plant, m) for m in ("warn", "refuse")}
        for mode, got in runs.items():
            if isinstance(got, Exception):
                checks.append((mode, "the plant", False, f"{type(got).__name__}: {getattr(got, 'stderr', '') or got}"))
                continue
            rc, out, p = got
            seen[mode] = (rc, SHA_SHAPE.sub("<sha>", out))
            mark = p["refuse" if mode in ("refuse", "zero") and cap.cls == "switch" else "warn"]
            said = render_said(out, mark)
            if mode == "zero":
                checks.append(("zero", "a value of 0 under refuse: exit 0, no breach line, no awk error",
                               rc == 0 and mark not in out and "BUDGET WARN" not in out and "awk:" not in out,
                               f"exit {rc} · {said}"))
            elif cap.cls == "switch":
                ok = (rc == 0) if mode == "warn" else (rc not in (0, None))
                checks.append((mode, f"exit {'0' if mode == 'warn' else 'non-zero'} and {mark!r}", ok and mark in out,
                               f"exit {rc} · {said}"))
            else:
                checks.append((mode, f"the outside enforcer ran, {mark!r} in its output", rc is not None and mark in out,
                               f"exit {rc} · {said}"))
        if cap.cls != "switch":
            same = len(seen) == 2 and seen["warn"] == seen["refuse"]
            checks.append(("warn and refuse", "the same exit and output", same,
                           "identical" if same else f"warn {seen.get('warn')!r:.300} · refuse {seen.get('refuse')!r:.300}"))
            try:
                budgets.resolve_caps([cap.name], str(derive_source_top()))
                checks.append(("reader", "budgets.resolve_caps refuses an outside cap", False, "it answered"))
            except policy.Refusal as exc:
                checks.append(("reader", "budgets.resolve_caps refuses an outside cap", "outside the switch" in exc.why, str(exc)))
        if cap.home.startswith("policy:"):
            checks.append(check_policy_home_family(t / "census", cap))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def check_policy_home_family(t, cap):
    """A copy of the census at `t`, at the census's own path, its `policy:` home row `cap` read `family =
    false`: `read_cap_census` must refuse it naming the row, since `budgets.<cap>` in the policy file would
    be a second home for the key's value (PLAY-dOrderedCharter-27). -> one check."""
    what = "a census copy with the row's family false refuses naming the row"
    src = (KIT / budgets.CENSUS).read_text(encoding="utf-8").replace("\r\n", "\n")
    at = src.find(f'name = "{cap.name}"\n')
    end = src.find("[[cap]]", at) if at >= 0 else -1
    end = len(src) if end < 0 else end
    row = src[at:end] if at >= 0 else ""
    if "family = true" not in row:
        return ("family false", what, False, f"no `family = true` line in {cap.name}'s row to plant against")
    write_case_file(t, budgets.derive_census_rel(), src[:at] + row.replace("family = true", "family = false") + src[end:])
    try:
        budgets.read_cap_census(t)
        return ("family false", what, False, "the census read")
    except policy.Refusal as exc:
        return ("family false", what, cap.name in exc.why and cap.home in exc.why, str(exc))


def seed_budget_pin(cap_name, needle, row=None):
    """A plant of `budgets.pinned` naming `cap_name`, with `row` appended to the kit copy's census."""
    def seed(repo, kit, rows):
        if row:
            write_edit(kit / budgets.CENSUS, lambda t: t + row)
        write_edit(Path(repo, *POLICY_FILE), lambda t: t.replace("pinned = []", f'pinned = ["{cap_name}"]'))
        return "budgets.pinned", needle
    return seed


def seed_family_value(repo, kit, rows):
    write_edit(Path(repo, *POLICY_FILE), lambda t: t.replace("pinned = []", "pinned = []\nrole-body = 9000"))
    return "budgets.role-body", "role-body is a family cap"


# A planted row whose enforcer no install holds, so `ships = false` and no `kit` or `installed`.
EXEMPT_ROW = ('\n[[cap]]\nname = "zz-exempt"\nclass = "exempt"\nunit = "bytes"\nenforcer = "{prefix}/zz.sh"\n'
              'home = "constant:{prefix}/zz.sh:ZZ"\nfamily = false\nresearch = 0\nships = false\n')
# AC1's four plants on the policy file, each graded by `arm_schema` through `validate`.
BUDGET_SCHEMA_SEEDS = {
    "budgets-pinned-outside": seed_budget_pin("codex-instructions", "codex-instructions is consumer, outside the switch"),
    "budgets-pinned-exempt": seed_budget_pin("zz-exempt", "zz-exempt is exempt, outside the switch", EXEMPT_ROW),
    "budgets-pinned-unknown": seed_budget_pin("no-such-cap", "no-such-cap names no row of the cap census"),
    "budgets-family-value": seed_family_value,
}


def seed_ambiguous_registry(repo, kit, rows):
    """`census-ambiguous-registry` (TOOL-dGroundRules-34 S13): two deployer registries in a receipt-less
    repository, `<d>` one deep (this kit's tool root) and two deep (RELOCATED_PREFIX's), both inside the
    window `derive_registry_tree` searches, so the tree is never guessed to be gov's at either."""
    found = sorted(posixpath.join(d, REGISTRY_REL) for d in
                   (budgets.derive_tool_root(), posixpath.dirname(RELOCATED_PREFIX.rstrip("/"))))
    for rel in found:
        write_case_file(repo, rel, "")
    return ", ".join(found), f"{len(found)} {REGISTRY_REL} candidates"


def run_budget_case(name):
    """The named outcome cases of the size switch (AC2, AC3, AC4, AC7, AC9, AC10, AC11), each over its
    own repositories under one temp root, printing one line per observation."""
    top, checks = derive_source_top(), []
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        census = budgets.read_cap_census(top)
        lrel, ltext, lrows = read_source_limits()
        no_agents = "".join(ln for ln in ltext.splitlines(True) if not ln.startswith("AGENTS.md\t"))
        bud = [sys.executable, KIT / "budgets.py"]
        if name == "budgets-pinned-warn":
            rc, out, _p = run_cap_plant(t / "pin", census["AGENTS.md"], derive_template_size_plant, "warn", 'pinned = ["AGENTS.md"]\n')
            checks.append(("pinned under warn", "exit 1 naming budgets.pinned", rc == 1 and "budgets.pinned" in out,
                           f"exit {rc} · {render_said(out, 'budgets.pinned')}"))
            rc, out, _p = run_cap_plant(t / "free", census["AGENTS.md"], derive_template_size_plant, "warn")
            checks.append(("unpinned under warn", "exit 0 printing BUDGET WARN", rc == 0 and "BUDGET WARN" in out,
                           f"exit {rc} · {render_said(out, 'BUDGET WARN')}"))
        elif name == "budgets-two-homes":
            line = lrows["AGENTS.md"][1]
            r = build_cap_repo(t / "both", {lrel: ltext}, "warn", '"AGENTS.md" = 30000\n')
            rc, out = run_case_argv(r, [*bud, "resolve", "AGENTS.md"])
            want = f"policy: refused · {lrel}:{line} · budgets.AGENTS.md is held in both homes"
            checks.append(("row and key", "exit 2 naming both homes", rc == 2 and out.strip() == want, f"exit {rc} · {out.strip()}"))
            r = build_cap_repo(t / "key", {lrel: no_agents}, "warn", '"AGENTS.md" = 30000\n')
            rc, out = run_case_argv(r, [*bud, "resolve", "AGENTS.md"])
            checks.append(("key alone", "30000 with source file", rc == 0 and out.strip() == "AGENTS.md\t30000\twarn\tfile", f"exit {rc} · {out.strip()!r}"))
        elif name == "budgets-limits-reader":
            r = build_cap_repo(t / "r", {lrel: no_agents, "consumer/consumer.sh": "#!/bin/sh\necho reads no cap\n"},
                               "warn", '"AGENTS.md" = 20480\n')
            _n, _pop, found = ARM["arm_limits_readers"].run(r, KIT)
            checks.append(("unplanted", "arm_limits_readers green", not found, f"{found or 'no finding'}"))
            write_case_file(r, "scripts/reader.sh", f"#!/bin/sh\ncat {lrel}\n")
            run_fixture_git(r, "add", "scripts/reader.sh")
            _n, _pop, found = ARM["arm_limits_readers"].run(r, KIT)
            checks.append(("a script reading the limits file", "red naming it", [k for k, _w in found] == ["scripts/reader.sh"], f"{found}"))
        elif name == "budgets-census-join":
            enforcers = {derive_enforcer_rel(c): (top / derive_enforcer_rel(c)).read_bytes() for c in census.values()}
            reg = posixpath.join(budgets.derive_tool_root(), REGISTRY_REL)  # the repository stands for gov's tree
            r = build_cap_repo(t / "r", {**enforcers, lrel: ltext, reg: (top / reg).read_bytes()}, "warn",
                               copies=(budgets.derive_kit_rel().rstrip("/"),))
            _n, _pop, found = arm_cap_census(r, KIT)
            checks.append(("the census's enforcers copied whole", "arm_cap_census green", not found, f"{found or 'no finding'}"))
            ll = derive_enforcer_rel(census["line-length"])
            write_case_file(r, ll, enforcers[ll] + b'\n"$PY_BIN" "$pk/budgets.py" resolve no-such-cap\n')
            _n, _pop, found = arm_cap_census(r, KIT)
            checks.append(("a request for no-such-cap", "red naming it", any(k == "no-such-cap" for k, _w in found), f"{found}"))
            write_case_file(r, ll, enforcers[ll])
            kit_census = Path(r, budgets.derive_kit_rel(), budgets.CENSUS)
            write_edit(kit_census, lambda x: x + EXEMPT_ROW.replace("zz-exempt", "zz-planted"))
            _n, _pop, found = arm_cap_census(r, KIT)
            checks.append(("a census row with no case", "red naming it", any(k == "zz-planted" and "case" in w for k, w in found), f"{found}"))
        elif name == "budgets-switch-refuse":
            for mode, want in (("refuse", 1), ("warn", 0)):
                r = build_cap_repo(t / mode, {lrel: ltext}, mode)
                rc, out = run_case_argv(r, [*bud, "check", "AGENTS.md", "999999"])
                checks.append((f"enforce = {mode}", f"exit {want} naming budgets.enforce", rc == want and "budgets.enforce" in out, f"exit {rc} · {out.strip()}"))
        elif name == "budgets-unset-derived":
            # TOOL-dGroundRules-62 S4: the unset cap's derived default is no file value, under the last valid
            # revision too, while a file that does not parse with none before it still refuses. (a) one
            # unparsed commit; (b) V warn pinning the cap, then C unparsed; (c) V warn, no pin, then C.
            v = lrows["AGENTS.md"][0]
            unparsed = lambda r: write_policy(r, '[budgets]\nenforce = refuse\n')
            for repo, extra, post, mode, rule, told in (
                    ("a", "enforce = refuse\n", None, "refuse", budgets.READER_REFUSED, 1),
                    ("b", 'pinned = ["AGENTS.md"]\n', unparsed, "refuse", "budgets.pinned names it", 0),
                    ("c", "", unparsed, "warn", "budgets.enforce is warn", 0)):
                r = build_cap_repo(t / repo, {lrel: ltext}, "warn", extra, post=post)
                rc, out = run_case_argv(r, [*bud, "resolve", "--explain", "AGENTS.md"])
                row, said = f"AGENTS.md\t{v}\t{mode}\tdefault", out.count("policy: refused")
                checks.append((f"repository ({repo})", f"{row!r}, the rule {rule!r}, {told} refusal line(s)",
                               rc == 0 and row in out.splitlines() and f" · {rule} · " in out and said == told,
                               f"exit {rc} · said {said} time(s) · {render_said(out, 'budgets: AGENTS.md')}"))
        elif name == "budgets-no-kit":
            rc, out, _p = run_cap_plant(t / "r", census["manifest-bytes"], lambda c: derive_manifest_plant(c, kit=False), "refuse")
            told = out.count("no policy kit is installed")
            checks.append(("no policy kit", "check 7 refuses and the absence is said once",
                           rc == 1 and "MANIFEST check 7 FAILED" in out and told == 1,
                           f"exit {rc} · said {told} time(s) · {render_said(out, 'check 7 FAILED')}"))
        elif name == "budgets-zero-cap":
            # TOOL-dGroundRules-21 S28: a cap of 0 is valid, and unchecked, as its census home holds 0 today.
            cap = census["index-lines"]
            p = derive_hygiene_plant(cap)
            r = build_cap_repo(t / "r", p["files"], "refuse", f'"{cap.name}" = 0\n')
            rc, out = run_case_argv(r, [sys.executable, KIT / "policy.py", "check"])
            checks.append((f'"{cap.name}" = 0', "policy.py check exit 0, the file valid", rc == 0 and " is valid" in out,
                           f"exit {rc} · {out.strip()}"))
            rc, out = run_case_argv(r, p["argv"])
            checks.append((f'"{cap.name}" = 0, an index over every other value, under refuse', "the enforcer exits 0",
                           rc == 0 and "check 6 FAILED" not in out and "check 7 FAILED" not in out,
                           f"exit {rc} · {render_said(out, 'FAILED')}"))
            # The control: the same index under a value it is over refuses, so the 0 above is what passed it.
            r = build_cap_repo(t / "control", p["files"], "refuse", f'"{cap.name}" = 10\n')
            rc, out = run_case_argv(r, p["argv"])
            checks.append((f'"{cap.name}" = 10, the same index, under refuse', "the enforcer refuses",
                           rc not in (0, None), f"exit {rc} · {render_said(out, 'FAILED')}"))
        elif name == "budgets-reader-refused":
            # TOOL-dGroundRules-21 S31: a reader that refuses gives the cap `refuse`, never `warn`, and the
            # refusal prints once; with no launcher the enforcer takes its no-kit branch and says why.
            cap = census["AGENTS.md"]
            subject = "x" * 49153  # over the handed-in default, the value a refused landed read leaves
            r = build_cap_repo(t / "two", {lrel: ltext, cap.name: subject}, "warn")
            for remote in ("a", "b"):
                run_fixture_git(r, "remote", "add", remote, r.as_posix())
            rc, out = run_case_argv(r, ["bash", derive_enforcer_path(cap), cap.name])
            told = out.count("Name it: export GOV_REMOTE=<remote>.")
            checks.append(("two remotes, no GOV_REMOTE, under warn", "refused, the ladder's refusal said once",
                           rc not in (0, None) and told == 1 and "BUDGET WARN" not in out,
                           f"exit {rc} · said {told} time(s) · {render_said(out, 'FAILED')}"))
            stubs = t / "stubs"
            for launcher in ("python3", "python", "py"):
                write_case_file(stubs, launcher, "#!/bin/sh\nexit 9009\n")
                os.chmod(stubs / launcher, 0o755)
            r = build_cap_repo(t / "bare", {lrel: ltext, cap.name: subject}, "warn")
            rc, out = run_case_argv(r, ["bash", derive_enforcer_path(cap), cap.name],
                                    env={"PATH": stubs.as_posix() + os.pathsep + os.environ.get("PATH", ""),
                                         "GOV_PYTHON": None, "TEMPLATE_SIZE_PY": None})
            checks.append(("no python launcher", "refused, saying no launcher resolved",
                           rc not in (0, None) and "no python launcher" in out, f"exit {rc} · {render_said(out, 'launcher')}"))
        elif name == "limits-reader-docstring":
            # TOOL-dGroundRules-21 S29, S30: a docstring, and a comment, naming the limits file, each with a read
            # shape on its line, are no readers; a line that reads it is.
            doc = f'"""Never cat {budgets.LIMITS_NAME} here: open(...) it through budgets.py."""\n# cat {budgets.LIMITS_NAME}\n'
            r = build_cap_repo(t / "r", {lrel: ltext, "scripts/notes.py": doc}, "warn")
            _n, _pop, found = ARM["arm_limits_readers"].run(r, KIT)
            checks.append(("a docstring and a comment", "arm_limits_readers green", not found, f"{found or 'no finding'}"))
            write_case_file(r, "scripts/notes.py", doc + f'rows = open("{budgets.LIMITS_NAME}").read()\n')
            _n, _pop, found = ARM["arm_limits_readers"].run(r, KIT)
            checks.append(("a line that opens it", "red naming that file", [k for k, _w in found] == ["scripts/notes.py"], f"{found}"))
        elif name == "budgets-correctness-kept":
            bm = "memory/guides/BUILD-METHOD.md"
            r = build_cap_repo(t / "r", {lrel: ltext, bm: "**Budget: <=1 bytes, <=1 lines**\nbody\n"}, "warn")
            rc, out = run_case_argv(r, ["bash", derive_enforcer_path(census[bm]), bm])
            checks.append(("a budget line disagreeing with its row, under warn", "exit 6", rc == 6,
                           f"exit {rc} · {render_said(out, 'check 6 FAILED')}"))
        elif name == "census-receiptless-target":
            # TOOL-dGroundRules-29: no receipt and no registry, every row announced and none graded; this
            # kit's registry copied in under its tool root, the tree reads as gov's and every enforcer reds.
            r = build_cap_repo(t / "r", {}, "warn")
            reg = posixpath.join(budgets.derive_tool_root(), REGISTRY_REL)
            for planted in (False, True):
                if planted:
                    write_case_file(r, reg, (top / reg).read_bytes())
                with contextlib.redirect_stdout(io.StringIO()) as said:
                    _n, _pop, found = arm_cap_census(r, KIT)
                told = [ln for ln in said.getvalue().splitlines() if ln.startswith("cap census: ")]
                red = {k for k, w in found if "is not a file" in w}
                if planted:
                    checks.append((f"{reg} copied in", "no announce and a finding naming every row",
                                   not told and red == set(census), f"{len(told)} announced · {len(red)} of {len(census)} row(s) red"))
                else:
                    ok = len(told) == len(census) and all(ln.endswith((" not installed", " · enforcer not shipped")) for ln in told)
                    checks.append(("no receipt and no registry", f"{len(census)} announce line(s) and no finding",
                                   ok and not found, f"{len(told)} announced · {found or 'no finding'}"))
        else:
            checks.append((name, "a known budgets case", False, "no such case"))
    except (subprocess.CalledProcessError, OSError, LookupError, KeyError, policy.Refusal) as exc:
        checks.append((name, "the fixture", False, f"{type(exc).__name__}: {getattr(exc, 'stderr', '') or exc}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


# A planted census row whose `constant:` home names a fixture file, for `budgets-home`.
HOME_ROW = ('\n[[cap]]\nname = "zz-home"\nclass = "consumer"\nunit = "bytes"\nenforcer = "{prefix}/zz/fixture.sh"\n'
            'home = "constant:{prefix}/zz/fixture.sh:FIXTURE_MAX"\nfamily = false\nresearch = 0\nships = false\n')


def run_budget_home(name):
    """`budgets-home` (PLAY-dOrderedCharter-6 AC8): a census row whose `constant:` home names a fixture file
    assigning FIXTURE_MAX=4096, then the same row over that file with no such line. `budgets.py home` prints
    4096 in its value column the first time, and exits 2 naming the file the second."""
    t, checks = Path(tempfile.mkdtemp(prefix="pol-")), []
    try:
        fixture = posixpath.join(budgets.derive_tool_root(), "zz", "fixture.sh")
        census = (KIT / budgets.CENSUS).read_text(encoding="utf-8").replace("\r\n", "\n") + HOME_ROW
        r = build_cap_repo(t / "r", {budgets.derive_kit_rel() + budgets.CENSUS: census,
                                     fixture: "#!/bin/sh\nFIXTURE_MAX=4096\n"}, "warn")
        home = [sys.executable, KIT / "budgets.py", "home", "zz-home"]
        rc, out = run_case_argv(r, home)
        checks.append(("a home assigning FIXTURE_MAX=4096", "exit 0 and 4096 in the value column",
                       rc == 0 and out.strip().split("\t")[-1] == "4096", f"exit {rc} · {out.strip()}"))
        write_case_file(r, fixture, "#!/bin/sh\n# no assignment of the key here\n")
        rc, out = run_case_argv(r, home)
        checks.append(("the same row, its file assigning nothing", f"exit 2 naming {fixture}",
                       rc == 2 and fixture in out and "4096" not in out, f"exit {rc} · {out.strip()}"))
    except (subprocess.CalledProcessError, OSError, policy.Refusal) as exc:
        checks.append((name, "the fixture", False, f"{type(exc).__name__}: {getattr(exc, 'stderr', '') or exc}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


REGISTRY_ROWS = ('[[point]]\nname = "point.doorbells"\npurpose = "p"\ncontract = "c"\n\n'
                 '[[point]]\nname = "point.harness-adapters"\npurpose = "p"\ncontract = "c"\n\n'
                 '[[adapter]]\npoint = "point.harness-adapters"\nname = "codex"\n')
REGISTRY_BELL = '\n[[adapter]]\npoint = "point.doorbells"\nname = "stub-bell"\n'


def run_registry_arm(name):
    """`registry-arm` (TOOL-dWellOiledMachine-55 AC6): `check_value`'s registry arm, end to end through
    `policy.py get` in a case repository holding this kit's copy and a planted runtime point registry beside
    it, its policy file setting `deps.messaging = "stub-bell"` and `runtime.owner-harness = "codex"`. With
    no `[[adapter]]` at `point.doorbells` the bell is refused, exit non-zero, naming the point; with a row
    registering it there, it is admitted; `codex`, registered at `point.harness-adapters`, prints and exits
    0. Red against an arm admitting any name: the unregistered bell reads back."""
    t, checks = Path(tempfile.mkdtemp(prefix="pol-")), []
    try:
        kit_rel = budgets.derive_kit_rel()
        # the runtime kit's directory name, derived from this install, never spelled as a path segment
        rt = posixpath.join(budgets.derive_tool_root(), resolve_kit_dir("runtime", policy.POINTS_FILE, KIT).name,
                            policy.POINTS_FILE)
        r = build_cap_repo(t / "r", {rt: REGISTRY_ROWS}, "warn",
                           extra='\n[deps]\nmessaging = "stub-bell"\n\n[runtime]\nowner-harness = "codex"\n',
                           copies=(kit_rel,))
        get = [sys.executable, Path(r, kit_rel, "policy.py"), "get"]
        rc, out = run_case_argv(r, [*get, "deps.messaging"])
        checks.append(("no adapter row at point.doorbells", "stub-bell refused, naming the point",
                       rc != 0 and "point.doorbells" in out and out.strip() != "stub-bell", f"exit {rc} · {render_said(out, 'stub-bell')}"))
        write_case_file(r, rt, REGISTRY_ROWS + REGISTRY_BELL)
        rc, out = run_case_argv(r, [*get, "deps.messaging"])
        checks.append(("a planted row registering stub-bell at point.doorbells", "stub-bell admitted, exit 0",
                       rc == 0 and out.strip() == "stub-bell", f"exit {rc} · {render_said(out, 'stub-bell')}"))
        rc, out = run_case_argv(r, [*get, "runtime.owner-harness"])
        checks.append(("codex registered at point.harness-adapters", "codex printed, exit 0",
                       rc == 0 and out.strip() == "codex", f"exit {rc} · {render_said(out, 'codex')}"))
    except (subprocess.CalledProcessError, OSError, LookupError, policy.Refusal) as exc:
        checks.append((name, "the fixture", False, f"{type(exc).__name__}: {getattr(exc, 'stderr', '') or exc}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


BUDGET_CASES = ("budgets-pinned-warn", "budgets-two-homes", "budgets-limits-reader", "budgets-census-join",
                "budgets-switch-refuse", "budgets-no-kit", "budgets-correctness-kept", "budgets-zero-cap",
                "budgets-reader-refused", "limits-reader-docstring", "budgets-unset-derived")


def run_ships_join(name):
    """`budgets-ships-join` (TOOL-dGroundRules-17): the census rows carrying `ships = false` are exactly
    those whose enforcer the deployer's registry exempts, an `[[exempt]]` path equal to the enforcer or
    a directory above it, both ways. The registry is `<tool-root>/govkit/registry.toml`, the tool root this kit's own
    in the source repository, which no adopter holds. One line per row either side names, and a WRONG
    where the registry names no census enforcer, which would join nothing. TOOL-dGroundRules-23: each
    shipped row's `kit` and `installed` equal what govkit's own `resolve_entry` under `canonical_ctx`
    says, and no other entry writes its enforcer; a census with no shipped row is a WRONG too."""
    top = derive_source_top()
    reg = top / budgets.derive_tool_root() / REGISTRY_REL
    try:
        census = budgets.read_cap_census(top)
        exempt = [str(r.get("path")) for r in tomllib.loads(reg.read_text(encoding="utf-8")).get("exempt", [])]
    except (OSError, tomllib.TOMLDecodeError, policy.Refusal) as exc:
        return print_checks(name, [(name, "the census and the registry", False, f"{type(exc).__name__}: {exc}")])
    checks, rows = [], 0
    for cap in census.values():
        by = next((p for p in exempt if cap.enforcer == p or cap.enforcer.startswith(p + "/")), None)
        rows += by is not None
        if by or not cap.ships:
            checks.append((cap.name, "ships = false exactly where the registry exempts its enforcer",
                           bool(by) != cap.ships, f"{cap.enforcer} · {'exempt as ' + by if by else 'not exempt'} · "
                           f"ships = {str(cap.ships).lower()}"))
    checks.append(("the join", "a census enforcer the registry exempts", rows > 0,
                   f"{rows} row(s) of {len(census)}, exempt by {reg.relative_to(top).as_posix()}"))
    # TOOL-dGroundRules-23: each shipped row's `kit` and `installed` against what the deployer's own
    # resolver says the entry writes, both ways: the row's entry writes its enforcer at `installed`, and
    # no other entry writes that source. A `ships = false` row carrying either field never gets here:
    # read_cap_census refuses it above, naming the row, and that Refusal is this case's WRONG.
    troot = budgets.derive_tool_root()
    try:  # TOOL-dGroundRules-34 S7, S8: the working tree's deployer, the one sanctioned read outside a snapshot
        gk = resolve_govkit(top)
    except RuntimeError as exc:
        checks.append(("the deployer", "the deployer is located", False, str(exc)))
        return print_checks(name, checks)
    try:
        spec = importlib.util.spec_from_file_location("govkit_ships_join", gk)
        govkit = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(govkit)
    except Exception as exc:  # noqa: BLE001 (a deployer that does not import is this case's WRONG)
        checks.append(("the deployer", "the deployer loads", False, f"{gk.relative_to(top).as_posix()}: {type(exc).__name__}: {exc}"))
        return print_checks(name, checks)
    try:  # TOOL-dGroundRules-32 S8: the registry read the deployer's `shipped` verb makes, its refusal naming every problem
        descs = govkit.read_shipped_descriptors(top)
    except govkit.Refusal as exc:
        checks.append(("the deployer", "every registry descriptor reads", False, str(exc).replace("\n", "; ")))
        return print_checks(name, checks)
    try:
        writes = {eid: govkit.resolve_entry(top, desc, govkit.canonical_ctx(eid))["writes"]
                  for eid, (desc, _p) in descs.items()}
    except Exception as exc:  # noqa: BLE001 (a deployer that does not resolve is this case's WRONG)
        checks.append(("the deployer", "the deployer resolves every entry", False,
                       f"{gk.relative_to(top).as_posix()}: {type(exc).__name__}: {exc}"))
        return print_checks(name, checks)
    shipped = [cap for cap in census.values() if cap.ships]
    for cap in shipped:
        src = budgets.resolve_prefix_token(cap.enforcer, troot)
        hits = sorted((eid, dest) for eid, w in writes.items() for dest, row in w.items() if row.get("src") == src)
        want = [(cap.kit, budgets.resolve_prefix_token(cap.installed, troot))]
        checks.append((cap.name, "its kit writes its enforcer at installed, and no other entry writes it",
                       hits == want, f"row: kit {cap.kit} · installed {cap.installed} · the resolver writes {src} as "
                       f"{', '.join(f'{e} -> {d}' for e, d in hits) or 'no entry'}"))
    checks.append(("the destination join", "a shipped census row", bool(shipped),
                   f"{len(shipped)} shipped row(s) of {len(census)}, against {len(writes)} registry entries "
                   f"resolved by {gk.name}"))
    return print_checks(name, checks)


FIXTURES_LEG = "policy fixtures"
# A shell enforcer's `.` or `source` line, its operand the file it sources.
SOURCED = re.compile(r"""^\s*(?:\.|source)\s+["']?([^"'\s;)]+)""", re.M)


def derive_enforcer_imports(top, rel):
    """The files in the enforcer's own directory that the repo-relative enforcer `rel` reaches, read
    transitively, sorted: each module a Python file imports, at any depth of its body, that sits beside
    it, and each file a shell file sources that sits beside it, its operand read by basename
    (TOOL-dGroundRules-25 S24). An edit to one of them changes what the enforcer runs, so the leg whose
    cases run the enforcer must run on it too (gotcha held-suite-guard-misses-a-sibling-kit). A file
    that does not read or parse reaches nothing."""
    out, todo = set(), [rel]
    while todo:
        cur = todo.pop()
        here = posixpath.dirname(cur)
        text = policy.read_text_or_none(Path(top, cur)) or ""
        found = []
        if cur.endswith(".py"):
            try:
                tree = ast.parse(text)
            except SyntaxError:
                tree = ast.Module(body=[], type_ignores=[])
            for n in ast.walk(tree):
                if isinstance(n, ast.Import):
                    found += [a.name.split(".")[0] + ".py" for a in n.names]
                elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
                    found.append(n.module.split(".")[0] + ".py")
        elif cur.endswith(".sh"):
            found = [posixpath.basename(m[1]) for m in SOURCED.finditer(text)]
        for f in found:
            dep = posixpath.join(here, f)
            if dep != rel and dep not in out and Path(top, dep).is_file():
                out.add(dep)
                todo.append(dep)
    return sorted(out)


def read_legs_for(top, checker, paths):
    """`python <checker> --legs-for -` run at `top` with `paths` on stdin -> {path: the legs whose guard
    it trips}: gov's one trip rule, never a second one spelled here (TOOL-dGroundRules-25 S25). A
    checker that does not run or exits non-zero is a RuntimeError naming it."""
    try:
        p = subprocess.run([sys.executable, str(checker), "--legs-for", "-"], cwd=top, input="\n".join(paths),
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    except OSError as exc:
        raise RuntimeError(f"{checker.name} did not run: {exc}") from None
    if p.returncode:
        raise RuntimeError(f"{checker.name} --legs-for exited {p.returncode}: {render_said(p.stdout + p.stderr, 'REFUSING')}")
    legs, cur = {}, None
    for ln in p.stdout.replace("\r", "").split("\n"):
        if ln.startswith("  ") and cur is not None and " <- " in ln and not ln.strip().startswith("UNEVALUATED "):
            legs[cur].add(ln.strip().split(" <- ", 1)[0])
        elif ln and not ln.startswith((" ", "legs-for:")):
            cur = ln.removesuffix(" (not tracked at HEAD)")
            legs.setdefault(cur, set())
    return legs


def run_fixtures_guard_census(name):
    """`fixtures-guard-census` (TOOL-dGroundRules-20): every path a `budgets-cap-` case runs must trip
    the `policy fixtures` leg, by the spec-token checker's `--legs-for -` under this kit's tool root in
    the source repository, gov's one trip rule (TOOL-dGroundRules-25 S25): each distinct census
    enforcer, each file `derive_enforcer_imports` finds it reaching (S24), and `gate-legs.json`, which
    this case reads (S23). An edit to one outside the guard skips the leg that runs it. One line per
    path, and a WRONG where the census has no row, the manifest no such leg, or the checker is absent
    or refuses, since a join over nothing, or with no judge, proves nothing."""
    top, troot = derive_source_top(), budgets.derive_tool_root()
    legs = top / troot / "gate-legs.json"
    checker = top / budgets.resolve_prefix_token("{prefix}/check-spec-tokens.py", troot)
    reg = top / budgets.resolve_prefix_token("{prefix}/govkit/registry.toml", troot)
    try:
        census = budgets.read_cap_census(top)
        row = next((r for r in json.loads(legs.read_text(encoding="utf-8")) if r.get("name") == FIXTURES_LEG), None)
        descs = {str(e.get("id")): budgets.resolve_prefix_token(str(e.get("descriptor")), troot)
                 for e in tomllib.loads(reg.read_text(encoding="utf-8")).get("entry", []) if isinstance(e, dict)}
    except (OSError, ValueError, AttributeError, policy.Refusal) as exc:
        return print_checks(name, [(name, "the census, the gate manifest and the registry", False,
                                    f"{type(exc).__name__}: {exc}")])
    runs = {legs.relative_to(top).as_posix(): ["this case, which reads it"]}
    for cap in census.values():
        e = budgets.resolve_prefix_token(cap.enforcer, troot)
        runs.setdefault(e, []).append(CAP_CASE_PREFIX + cap.name)
        for dep in derive_enforcer_imports(top, e):
            runs.setdefault(dep, []).append(f"{e}, which reaches it")
    # TOOL-dGroundRules-32 S3, S10: each census kit's descriptor, from the registry's `descriptor` field;
    # each kit of this kit's `requires` closure, its descriptor and its `[adopt]` script, which the
    # fresh-target case installs and runs; and run-gates' descriptor and the `regen.py` beside it, which
    # that case runs too. None is typed here: an id the registry lacks has no path to grade, so a WRONG.
    closure, missed = derive_requires_closure([tomllib.loads((KIT / "kit.toml").read_text(encoding="utf-8"))["id"]])
    owed = [(k, "a census kit's descriptor") for k in dict.fromkeys(c.kit for c in census.values() if c.kit)]
    owed += [(k, "a requires-closure kit's descriptor") for k in closure] + [("run-gates", "the fresh-target case")]
    for kid, why in owed:
        if kid not in descs:
            missed.append(f"{kid} is {why} and no entry of {reg.relative_to(top).as_posix()}")
            continue
        runs.setdefault(descs[kid], []).append(f"{why}, {kid}")
    for kid in closure + ["run-gates"]:
        d = descs.get(kid)
        try:
            desc = tomllib.loads((top / d).read_text(encoding="utf-8")) if d else {}
        except (OSError, tomllib.TOMLDecodeError) as exc:
            missed.append(f"the descriptor of {kid} does not read: {type(exc).__name__}: {exc}")
            continue
        home = posixpath.join(troot, desc["home"]) if desc.get("home") else posixpath.dirname(d or "")
        steps = [a.replace("{kit}", home) for a in (desc.get("adopt") or {}).get("argv", []) if "{kit}/" in a]
        for p in steps if kid != "run-gates" else [posixpath.join(home, "regen.py")]:
            runs.setdefault(p, []).append(f"the fresh-target case, which runs {kid}'s {posixpath.basename(p)}")
    checks = [("the join", f"a census row and the {FIXTURES_LEG} leg", bool(census) and row is not None,
               f"{len(runs)} path(s) of {len(census)} row(s) · leg {'found' if row else 'absent'} in "
               f"{legs.relative_to(top).as_posix()}")]
    checks += [("the registry", "every kit this case owes a path resolves", False, m) for m in missed]
    if not checker.is_file():
        return print_checks(name, checks + [("the judge", "the spec-token checker beside the manifest", False,
                                             f"{checker.relative_to(top).as_posix()} is absent, so no path was judged")])
    try:
        tripped = read_legs_for(top, checker, list(runs))
    except RuntimeError as exc:
        return print_checks(name, checks + [("the judge", "the spec-token checker's --legs-for", False, str(exc))])
    for p, why in runs.items():
        ok = FIXTURES_LEG in tripped.get(p, ())
        checks.append((p, f"trips the {FIXTURES_LEG} leg", ok, f"run by {', '.join(why[:3])}" if ok else
                       f"{p} is run by {', '.join(why[:3])} and trips no {FIXTURES_LEG} guard"))
    return print_checks(name, checks)


SOURCE_READS = set()  # what `add_source_read` kept: source files this process opened to read, top-relative
UNMAPPED_READS = set()  # the SOURCE_READS kept as spelled because `source_from_cache` refused their cache name
TRACE_ROOTS = []  # [the source top, the case temporary root or None, the source's git directories], set where `--fixture` installs the hook


def read_source_git_dirs(top):
    """The source's git directory and common directory, as git answers at `top` (TOOL-dGroundRules-38 S1),
    absolute and resolved: in a primary checkout one `.git` under the top level, twice; in a linked
    worktree two directories outside it. Asked of `top`, never of the caller's working directory.
    -> (git dir, common dir); RuntimeError naming rev-parse where git does not answer both."""
    out = policy.run_git(top, "rev-parse", "--path-format=absolute", "--git-dir", "--git-common-dir")
    dirs = (out or "").splitlines()
    if len(dirs) != 2 or not all(dirs):
        raise RuntimeError(f"git rev-parse --git-dir --git-common-dir at {Path(top).as_posix()} did not answer both")
    return tuple(os.path.realpath(d) for d in dirs)


# The read filter (TOOL-aLightenedLoop-3 S3), INLINED byte-identically from the canonical copy named
# on its marker line and gated by the resolve-python self-test; the spec-token checker carries it too.
# >>> read_open_py -- canonical copy: read_open.py in the gov lib dir (byte-identical; gated)
def derive_read_path(path, mode, flags):
    """-> (path, refused) for an `open` audit event that reads, or None for one that does not.

    A descriptor is None. With mode None the intent is in the flags, and any of `O_WRONLY`, `O_RDWR`
    or `O_CREAT` is None (TOOL-dGroundRules-43 S9); a mode that is not a string, or holds any of `w`,
    `a`, `x` or `+`, is None. A `.pyc` under a `__pycache__` directory is the source file it was
    compiled from (TOOL-dGroundRules-35 S1); a cache name `source_from_cache` refuses is kept as
    spelled, with `refused` true (TOOL-dGroundRules-52 S25). The path is returned through realpath.
    """
    if isinstance(path, int):
        return None
    if mode is None:
        if flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT):
            return None
    elif not isinstance(mode, str) or any(c in mode for c in "wax+"):
        return None
    p = os.fsdecode(path)
    refused = False
    # TOOL-dGroundRules-52 S20: no `.pyc.<digits>` cut, since the flag filter above drops importlib's temporary write
    if os.path.basename(os.path.dirname(p)) == "__pycache__" and p.endswith(".pyc"):
        try:
            p = importlib.util.source_from_cache(p)
        except ValueError:
            refused = True
    return os.path.realpath(p), refused
# <<< read_open_py


def add_source_read(event, args):
    """The audit hook `--fixture` installs before its first case (TOOL-dGroundRules-33 S2): an `open`
    event whose mode reads and writes nothing, a None mode read by its flags, which carry none of
    `O_WRONLY`, `O_RDWR` or `O_CREAT` (TOOL-dGroundRules-43 S9), on a path that resolves, against the working directory,
    under the source repository's top level, under no case's temporary directory and under neither of
    the source's git directories (TOOL-dGroundRules-38 S2: the snapshot's index and exclude-file copies
    are git's reads, never a source file's), is kept in SOURCE_READS, top-relative in `/` form. Only this process's reads are seen, never a subprocess's;
    `add_argv_reads` keeps the script a generic runner hands a child (TOOL-dFairHearing-48 S2). Outside it stay a file the
    child itself reads; a child of the seven inline `subprocess.run` sites that take neither runner, each naming a file a
    guard already covers or a fixture copy; and the two workflows checkers' own reads of the hook and the case file.
    A hook that raised would fail the very open it audits, so a path that does not resolve keeps nothing.
    A bytecode-cache read is kept as the source file it was compiled from (TOOL-dGroundRules-35 S1), so
    a warm load still records its `.py`; a cache name `source_from_cache` refuses is kept as spelled,
    and in UNMAPPED_READS too, so the trace names it (TOOL-dGroundRules-52 S25). The read filter itself
    is `derive_read_path`, the `read_open_py` block (TOOL-aLightenedLoop-3 S3)."""
    if event != "open" or not TRACE_ROOTS:
        return
    try:
        kept = derive_read_path(args[0], args[1], args[2])
        if kept is None:
            return
        p, refused = kept
        top, tmp, git_dirs = TRACE_ROOTS
        n = os.path.normcase(p)
        if any(n.startswith(os.path.normcase(d) + os.sep) for d in git_dirs):
            return
        if n.startswith(os.path.normcase(top) + os.sep) and not (tmp and n.startswith(os.path.normcase(tmp) + os.sep)):
            rel = os.path.relpath(p, top).replace(os.sep, "/")
            SOURCE_READS.add(rel)
            if refused:  # TOOL-dGroundRules-52 S25: named by the trace, never only counted by a set-aside
                UNMAPPED_READS.add(rel)
    except Exception:  # noqa: BLE001 - the hook must never fail an open
        return


def add_argv_reads(argv, cwd=None):
    """FH48 AC2: each argv element naming a file, read against `cwd` as the child reads it, kept by
    `add_source_read`, so the guard trace joins a script a child runs (TOOL-dFairHearing-48 S2)."""
    for a in argv:
        p = os.path.join(str(cwd or ""), str(a))
        if os.path.isfile(p):
            add_source_read("open", (p, "r", 0))


def check_guard_trace():
    """The guard trace's join (TOOL-dGroundRules-33 S3): every path `add_source_read` kept that exists
    under the source top when this runs (TOOL-dGroundRules-43 S9, the rest counted as absent) and git does
    not ignore (`derive_guardable_reads`, TOOL-dGroundRules-36), piped to the spec-token checker's
    `--legs-for -` through `read_legs_for`, gov's one trip rule, and a WRONG naming each path that trips
    no `policy fixtures` guard: an edit to it alone would skip the leg whose cases read it. The count
    line comes first, then the set-aside count on every run, so an empty trace is seen, and is a WRONG of
    its own, as is an ignore query or a checker that does not run: a join over nothing, or with no
    judge, proves nothing. WHAT THE JOIN CANNOT SEE (TOOL-dFairHearing-48 S2): a file a child itself reads,
    since the audit hook sees this process alone; a child of the seven inline `subprocess.run` sites that
    take neither generic runner, each naming a file a guard already covers or a fixture copy; and the two
    workflows checkers' own reads of the hook and the case file. -> (assertions, wrong)."""
    kept = sorted(SOURCE_READS)
    print(f"policy-fixture: guard-trace · {len(kept)} source read(s)")
    for p in sorted(UNMAPPED_READS):  # TOOL-dGroundRules-52 S25, before any set-aside can hide it
        print(f"policy-fixture: guard-trace · unmapped cache read {p}")
    top = derive_source_top()
    # TOOL-dGroundRules-43 S9: a read of a path absent now, a failed probe or a file since removed,
    # is no source file a guard could cover, so it is counted and set aside, never joined
    present = [p for p in kept if (top / p).exists()]
    print(f"policy-fixture: guard-trace · {len(kept) - len(present)} absent read(s) set aside")
    kept = present
    try:
        kept, n = derive_guardable_reads(kept, top)
    except RuntimeError as exc:
        print(f"policy-fixture: guard-trace · WRONG: {exc}, so no read was joined to the guard")
        return 1, 1
    print(f"policy-fixture: guard-trace · {n} ignored read(s) set aside")
    if not kept:
        print("policy-fixture: guard-trace · WRONG: no source read was traced, so nothing was joined to the guard")
        return 1, 1
    checker = top / budgets.resolve_prefix_token("{prefix}/check-spec-tokens.py", budgets.derive_tool_root())
    try:
        tripped = read_legs_for(top, checker, kept)
    except RuntimeError as exc:
        print(f"policy-fixture: guard-trace · WRONG: {exc}, so no read was joined to the guard")
        return 1, 1
    missed = [p for p in kept if FIXTURES_LEG not in tripped.get(p, ())]
    for p in missed:
        print(f"policy-fixture: guard-trace · WRONG {p} · not under the {FIXTURES_LEG} guard")
    return 1 + len(kept), len(missed)


def derive_guardable_reads(kept, top):
    """The kept reads git does not ignore (TOOL-dGroundRules-36 S1), asked of `git check-ignore --stdin`
    at `top`, so `.gitignore`, the exclude file and `core.excludesFile` decide and no pattern is spelled
    here. A path git ignores never reaches the runner's diff, so no guard can trip on it. Exit 1 means
    none is ignored; a git that does not start, or any other exit, is a RuntimeError naming
    check-ignore, never "nothing ignored". Paths go in and come out NUL-terminated under `-z`, through
    `os.fsencode` and `os.fsdecode`, so git never C-quotes one and no path is refused by a narrower
    encoding (TOOL-dGroundRules-52 S6, S14). -> (guardable, the count of kept paths set aside)."""
    env = {k: v for k, v in os.environ.items() if k not in policy.GIT_ENV_LEAKS}
    try:
        # bytes in: a text-mode pipe on Windows writes `\r\n`, and git reads `p\r` as a path no rule matches
        p = subprocess.run(["git", "-C", str(top), "check-ignore", "--stdin", "-z"],
                           input=b"".join(os.fsencode(k) + b"\0" for k in kept), env=env, capture_output=True)
    except OSError as exc:
        raise RuntimeError(f"git check-ignore did not run: {exc}") from None
    if p.returncode not in (0, 1):
        said = render_said((p.stdout + p.stderr).decode("utf-8", "replace"), "fatal")
        raise RuntimeError(f"git check-ignore exited {p.returncode}: {said}")
    ignored = {os.fsdecode(b) for b in p.stdout.split(b"\0") if b}
    return [k for k in kept if k not in ignored], sum(k in ignored for k in kept)


def check_guard_lines():
    """Every entry of the `policy fixtures` guard names a file git tracks (TOOL-dGroundRules-37 S1):
    the guard trips by its literal spelling, tracked or not, so the trace's join cannot see a dead
    entry, and a gitignored or never-staged path a sweep wrote there guards nothing the runner's
    `git diff` lists. Each entry, `{prefix}` resolved, is asked of `git ls-files` at the source top,
    the index and never the disk (S3), and one that lists nothing is a WRONG. The count line comes
    first (S2); a manifest that does not parse or holds no such row is a WRONG of its own, never zero
    dead lines. -> (assertions, wrong)."""
    top, troot = derive_source_top(), budgets.derive_tool_root()
    try:
        rows = json.loads((top / troot / "gate-legs.json").read_text(encoding="utf-8"))
        row = next((r for r in rows if r.get("name") == FIXTURES_LEG), None)
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print(f"policy-fixture: guard-trace · WRONG: the manifest did not parse: {exc}, so no guard line was checked")
        return 1, 1
    if row is None:
        print(f"policy-fixture: guard-trace · WRONG: the manifest holds no {FIXTURES_LEG} row, so no guard line was checked")
        return 1, 1
    guard = row.get("guard") or []
    print(f"policy-fixture: guard-trace · {len(guard)} guard line(s) checked")
    dead = [e for e in guard if not (policy.run_git(top, "ls-files", "--", budgets.resolve_prefix_token(e, troot)) or "").strip()]
    for e in dead:
        print(f"policy-fixture: guard-trace · WRONG guard {e} · names no file git tracks")
    return 1 + len(guard), len(dead)


ADOPTER_KITS =("policy", "memory-tree", "kickoff-manifest")  # the planted receipt's kits: no check-line-length
ADOPTER_PREFIX = "vendor/gov"  # the planted tool root, unlike gov's own, so `{prefix}` must be read from the receipt


def run_census_adopter_receipt(name):
    """`census-adopter-receipt` (TOOL-dGroundRules-22): a scratch repository on main holding an install
    receipt whose `kits` is ADOPTER_KITS and whose `prefix` is ADOPTER_PREFIX, each census enforcer of
    those kits copied from the source to its `installed` path there, and no deployer. `arm_cap_census`
    must announce `line-length · kit check-line-length not installed`, announce no `manifest-bytes`
    line and find nothing; with the planted `manifest-check.sh` deleted it must red naming
    `manifest-bytes` and that path; restored, it must find nothing."""
    top, checks = derive_source_top(), []
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        census = budgets.read_cap_census(top)
        planted = {budgets.resolve_prefix_token(c.installed, ADOPTER_PREFIX): (top / derive_enforcer_rel(c)).read_bytes()
                   for c in census.values() if c.kit in ADOPTER_KITS}
        receipt = json.dumps({"prefix": ADOPTER_PREFIX, "kits": list(ADOPTER_KITS)})
        r = build_cap_repo(t / "r", {**planted, RECEIPT_REL: receipt}, "warn")
        mb = budgets.resolve_prefix_token(census["manifest-bytes"].installed, ADOPTER_PREFIX)

        def run_census():
            with contextlib.redirect_stdout(io.StringIO()) as said:
                _n, _pop, found = arm_cap_census(r, KIT)
            return said.getvalue(), found
        said, found = run_census()
        want = "cap census: line-length · kit check-line-length not installed"
        checks.append(("the kits installed", f"{want!r}, no manifest-bytes announce and no finding",
                       want in said.splitlines() and "cap census: manifest-bytes ·" not in said and not found,
                       f"{render_said(said, 'line-length ·')} · {found or 'no finding'}"))
        Path(r, mb).unlink()
        _said, found = run_census()
        checks.append((f"{mb} deleted", "red naming manifest-bytes and its installed path",
                       any(k == "manifest-bytes" and mb in w for k, w in found), f"{found}"))
        write_case_file(r, mb, planted[mb])
        _said, found = run_census()
        checks.append((f"{mb} restored", "no finding", not found, f"{found or 'no finding'}"))
    except (subprocess.CalledProcessError, OSError, LookupError, KeyError, policy.Refusal) as exc:
        checks.append((name, "the fixture", False, f"{type(exc).__name__}: {getattr(exc, 'stderr', '') or exc}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def derive_window_edge_paths():
    """`census-window-edge`'s registries (TOOL-dGroundRules-39 S3) -> (written, planted). `written`:
    REGISTRY_REL under this kit's tool root, one deep; under a `<d>` three deep, outside the window;
    and a bare `registry.toml` at the top level, under no `govkit/`. `planted`: REGISTRY_REL under
    RELOCATED_PREFIX's tool root, two deep, inside the window."""
    written = (posixpath.join(budgets.derive_tool_root(), REGISTRY_REL), posixpath.join("a/b/c", REGISTRY_REL),
               posixpath.basename(REGISTRY_REL))
    return written, posixpath.join(posixpath.dirname(RELOCATED_PREFIX.rstrip("/")), REGISTRY_REL)


def ask(call, *args):
    """`call(*args)`, or `refused <path>` where it raises a `policy.Refusal`: the one Refusal-to-value
    wrapper the census cases compare through (TOOL-dSafePassage-104 S2)."""
    try:
        return call(*args)
    except policy.Refusal as exc:
        return f"refused {exc.path}"


def run_census_window_edge(name):
    """`census-window-edge` (TOOL-dGroundRules-39 S1): the edges of the window `derive_census_tree`
    searches with no receipt. Over `derive_window_edge_paths`' written registries, each a copy of the
    source's, in a receipt-less repository it must answer ("source", this kit's tool root), the
    depth-3 and top-level files uncounted; with the planted depth-2 one added it must refuse naming exactly that one and the
    depth-1 one, its line reading `RED as planted`. An outcome case: an armed one's unplanted run
    would grade every census enforcer and find each absent."""
    written, planted = derive_window_edge_paths()
    checks, t = [], Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        registry = (derive_source_top() / written[0]).read_bytes()  # each plant a copy of the source's registry
        run_fixture_git(t, "init", "-q")
        for rel in written:
            write_case_file(t, rel, registry)
        want, got = ("source", budgets.derive_tool_root()), ask(policy.derive_census_tree, t)
        checks.append((", ".join(written), f"{want}, the depth-3 and top-level registries uncounted",
                       got == want, f"{got}"))
        write_case_file(t, planted, registry)
        want, got = f"refused {', '.join(sorted((written[0], planted)))}", ask(policy.derive_census_tree, t)
        checks.append((f"{planted} planted", want, got == want, "RED as planted" if got == want else f"{got}"))
    except (subprocess.CalledProcessError, OSError) as exc:
        checks.append((name, "the fixture", False, f"{type(exc).__name__}: {getattr(exc, 'stderr', '') or exc}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def run_census_source_receipt(name):
    """`census-source-receipt` (TOOL-dSafePassage-103 S3): gov's source-mode receipt, the keys govkit's
    source-mode update writes, in one scratch repository. Beside one registry it must answer ("source",
    this kit's tool root) with the legacy list graded; with its `mode` removed it must read as an
    adopter, the list not graded; with the registry deleted it must refuse naming the receipt; and
    with two registries it must refuse naming both, the search's own Refusal and not the receipt's.
    The registry is tracked and the list's home, read from its `legacy-homes` registration there,
    holds an empty file, so `check_legacy_graded`'s rule, a `source` census, a registration and its
    home a file (TOOL-dWitnessedBar-20 §8 F8), can answer true; each refusing scenario refuses at the
    census, before the registration is read."""
    written, planted = derive_window_edge_paths()
    checks, t = [], Path(tempfile.mkdtemp(prefix="pol-"))

    def derive_answer():
        tree = policy.derive_census_tree(t)
        return tree[0] if tree[0] == "adopter" else tree, policy.check_legacy_graded(t, KIT)
    try:
        registry = (derive_source_top() / written[0]).read_bytes()
        receipt = {"schema": 4, "mode": "source", "gov_source": ".", "prefix": budgets.derive_tool_root(),
                   "kits": list(ADOPTER_KITS), "files": []}
        run_fixture_git(t, "init", "-q")
        write_case_file(t, written[0], registry)
        run_fixture_git(t, "add", "--", written[0])  # `read_registrations` reads tracked files alone
        found = policy.read_legacy_registration(t)  # read from the scratch tree, never gov's descriptors
        if found is not None:
            write_case_file(t, found[1].home, b"")
        write_case_file(t, RECEIPT_REL, json.dumps(receipt))
        want, got = (("source", budgets.derive_tool_root()), True), ask(derive_answer)
        checks.append(("source-mode receipt", f"{want}", got == want, f"{got}"))
        write_case_file(t, RECEIPT_REL, json.dumps({k: v for k, v in receipt.items() if k != "mode"}))
        want, got = ("adopter", False), ask(derive_answer)
        checks.append(("adopter receipt", f"{want}", got == want, f"{got}"))
        write_case_file(t, RECEIPT_REL, json.dumps(receipt))
        Path(t, written[0]).unlink()
        want, got = f"refused {RECEIPT_REL}", ask(derive_answer)
        checks.append(("no registry", want, got == want, f"{got}"))
        write_case_file(t, written[0], registry)
        write_case_file(t, planted, registry)
        want, got = f"refused {', '.join(sorted((written[0], planted)))}", ask(derive_answer)
        checks.append(("source-mode receipt, two registries", want, got == want, f"{got}"))
    except (subprocess.CalledProcessError, OSError, policy.Refusal) as exc:
        checks.append((name, "the fixture", False, f"{type(exc).__name__}: {getattr(exc, 'stderr', '') or exc}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


# ---- the retry bound against the harnesses that refuse above it (TOOL-dBoundRoles-92 S4) ----------------

RETRIES_KEY = "roles.retries"
#: each harness source of the workflows kit, and whether it must declare the literal the join reads
RETRIES_SOURCES = {"unattended-build.template.js": True, "tier2-review.template.js": True, "unattended-unit.js": False}
ATTEMPTS_RE = re.compile(r"^const ATTEMPTS = \[([^\]\n]*)\]", re.M)


def derive_retries_join(maximum, sources):
    """[(source, ok, seen)] of the join: each `const ATTEMPTS = [...]` literal of a source's text spawns a stage
    once more than the retries it admits, so its length less one is `maximum`, the row's `max`; a source of
    RETRIES_SOURCES that must declare one and declares none is wrong, and any other is named."""
    out = []
    for source, text in sources.items():
        admits = [len([v for v in m.split(",") if v.strip()]) - 1 for m in ATTEMPTS_RE.findall(text)]
        out += [(source, n == maximum, f"admits {n} retries, {RETRIES_KEY} declares max {maximum}") for n in admits]
        if not admits:
            out.append((source, not RETRIES_SOURCES[source], "declares no ATTEMPTS literal"))
    return out


def run_retries_join(name):
    """The `max` of the RETRIES_KEY row joined to every ATTEMPTS literal of the workflows kit's harness sources,
    each of which throws on a larger value; then the same join over planted copies, each of which must red
    naming what moved: a literal one longer and one shorter in each declaring source, every literal gone, and
    a row with no maximum. WHAT IT DOES NOT CHECK: that a harness compares its argument with the literal."""
    maximum = next(r for r in policy.load_catalogue(KIT) if r["name"] == RETRIES_KEY)["allowed"].get("max")
    texts = {s: (resolve_kit_dir("workflows", s, KIT) / s).read_text(encoding="utf-8") for s in RETRIES_SOURCES}
    checks = [("live", source, ok, seen) for source, ok, seen in derive_retries_join(maximum, texts)]

    def check_plant(what, top, sources, *named):
        red = [s for s, ok, _seen in derive_retries_join(top, sources) if not ok]
        checks.append(("planted", what, red == list(named), f"red on {', '.join(red) or 'nothing'}"))
    declared = [s for s, must in RETRIES_SOURCES.items() if must]
    for source in declared:
        for what, value in (("gains an element", "[0, 1, 2, 3, 4, 5]"), ("loses one", "[0, 1, 2, 3]")):
            check_plant(f"{source} {what}", 4, {**texts, source: ATTEMPTS_RE.sub("const ATTEMPTS = " + value, texts[source])}, source)
    check_plant("no literal left", 4, {s: ATTEMPTS_RE.sub("", text) for s, text in texts.items()}, *declared)
    check_plant("a row with no maximum", None, texts, *declared)
    return print_checks(name, checks)


# ---- the live observation (TOOL-dGroundRules-10 S9) ------------------------------------------------

LIVE_LIMIT = 2
LIVE_BOUND = 900
STAMP = ("import sys, time\n"
         "name, log = sys.argv[1], sys.argv[2]\n"
         "with open(log, 'a', encoding='utf-8') as f:\n"
         "    f.write('start %s %d\\n' % (name, time.time_ns()))\n"
         "time.sleep(20)\n"
         "with open(log, 'a', encoding='utf-8') as f:\n"
         "    f.write('end %s %d\\n' % (name, time.time_ns()))\n")
# The one grant a live session carries, as its one `--settings` (TOOL-dWellOiledMachine-1 S7): every call
# the three scenarios make, the stamp script's Bash call, AC15's and AC17's Workflow calls and AC16's
# Agent calls. An untrusted fixture ignores a rule in its own `.claude/`, so the grant rides the argv.
LIVE_GRANT = {"permissions": {"allow": ["Bash(python stamp.py *)", "Workflow", "Agent"]}}


def render_workflow_prompt(runs, log):
    """A prompt asking for `runs` Workflow calls in ONE message, each a script of four agents that each
    run the stamp script under a name `r<run>-<agent>`."""
    blocks = []
    for r in range(1, runs + 1):
        blocks.append(
            "```js\nexport const meta = { name: 'live-limit-%d', description: 'four stamps' }\n"
            "await parallel([1, 2, 3, 4].map((i) => () => agent(`Run exactly this command with the Bash tool "
            "and nothing else, then reply done: python stamp.py r%d-${i} %s`)))\n```" % (r, r, log))
    return (f"Call the Workflow tool {'once' if runs == 1 else f'{runs} times in ONE message'}, "
            f"passing {'this script' if runs == 1 else 'these scripts, one per call'} as `script`, and do "
            "nothing else:\n\n" + "\n\n".join(blocks))


def render_spawn_prompt(log):
    return ("In ONE message, call the Agent tool three times with run_in_background true, each with the "
            "general-purpose type and this prompt, its name a1, a2 and a3 in turn: `Run exactly this command "
            f"with the Bash tool and nothing else, then reply done: python stamp.py <name> {log}`. Then wait "
            "for every agent that started and reply done.")


def derive_peak(lines, prefix=""):
    """-> (peak overlap, names that stamped) of the `start <name> <ns>` / `end <name> <ns>` lines whose
    name opens `prefix`; an end sorts before a start at the same instant."""
    events, names = [], set()
    for ln in lines:
        f = ln.split()
        if len(f) == 3 and f[0] in ("start", "end") and f[1].startswith(prefix) and f[2].isdigit():
            events.append((int(f[2]), 0 if f[0] == "end" else 1))
            names.add(f[1])
    peak = cur = 0
    for _ns, kind in sorted(events):
        cur += 1 if kind else -1
        peak = max(peak, cur)
    return peak, names


def read_tool_errors(stream):
    """-> the count of tool results the session's stream-json output marks as errors."""
    n = 0
    for ln in stream.splitlines():
        try:
            ev = json.loads(ln)
        except ValueError:
            continue
        content = (ev.get("message") or {}).get("content") if isinstance(ev, dict) else None
        n += sum(1 for c in content or [] if isinstance(c, dict) and c.get("type") == "tool_result" and c.get("is_error"))
    return n


def read_launch_verb():
    """-> the runtime kit's `launch.py`, found by `resolve_kit_dir` from this kit, or None. The policy kit
    never loads it: it runs the verb as a subprocess (TOOL-dWellOiledMachine-1 S7, PLAY-dOrderedCharter-7)."""
    try:
        return resolve_kit_dir("runtime", "launch.py", KIT) / "launch.py"
    except LookupError:
        return None


def run_live_session(claude, repo, prompt, log):
    """One headless session in `repo` -> (stamp lines, stream-json text, a failure or ""). Its argv is the
    runtime kit's `launch.py argv` with LIVE_GRANT as its one `--settings`, plus `--verbose`."""
    env = {k: v for k, v in os.environ.items() if k not in (*policy.SETTINGS_VARS, "CLAUDE_PROJECT_DIR")}
    verb = read_launch_verb()
    if verb is None:
        return [], "", "no runtime kit holding launch.py"
    try:
        made = subprocess.run([sys.executable, str(verb), "argv", "--prompt", prompt, "--output-format", "stream-json",
                               "--settings", json.dumps(LIVE_GRANT)], capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=60)
        argv = json.loads(made.stdout) if made.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired, ValueError) as exc:
        argv, made = None, exc
    if not isinstance(argv, list) or not argv:
        return [], "", f"launch.py argv gave no argv: {getattr(made, 'stderr', made)}"
    try:
        p = subprocess.run([claude, *argv[1:], "--verbose"], cwd=repo, env=env, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=LIVE_BOUND)
        why = "" if p.returncode == 0 else f"claude exited {p.returncode}: {(p.stderr or '').strip()[:300]}"
        stream = p.stdout
    except (OSError, subprocess.TimeoutExpired) as exc:
        why, stream = f"claude did not finish: {exc}", ""
    lines = Path(log).read_text(encoding="utf-8").splitlines() if Path(log).is_file() else []
    return lines, stream, why


def run_live():
    """`--live`: a fixture repository whose policy sets the limit to LIVE_LIMIT, its settings rendered by
    `policy.py settings --write`, and headless `claude -p` sessions whose agents each run the stamp
    script, a start and an end line around a 20-second sleep. Each scenario runs under the render and
    under the control, `{}` as the settings. AC15: a Workflow of four agents peaks at most at the limit,
    and the control at 3 or more. AC16: three background Agents in one message stamp at most the limit
    at once, the third's tool result an error with no stamp of its own; the control stamps all three,
    overlapping. AC17: two Workflow runs of four in one message, each run's peak at most the limit; the
    session's total peak is printed, never asserted. Exit 0 every check held, 1 one did not, 2 no
    `claude` on PATH."""
    claude = shutil.which("claude")
    if claude is None:
        print("policy-live: NOT RUN — no claude on PATH, and a run that observed nothing is never a pass")
        return 2
    if read_launch_verb() is None:
        print("policy-live: NOT RUN — no runtime kit")
        return 2
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        repo = build_reader_repo(t / "r", LIMIT_POLICY.format(n=LIVE_LIMIT))
        Path(repo, "stamp.py").write_text(STAMP, encoding="utf-8", newline="\n")
        for control in (False, True):
            arm = "control, no env" if control else f"settings at {LIVE_LIMIT}"
            if control:
                write_settings(repo, None)
            else:
                p = subprocess.run([sys.executable, str(KIT / "policy.py"), "settings", "--write"], cwd=repo,
                                   capture_output=True, text=True, encoding="utf-8", errors="replace")
                checks.append((arm, "policy.py settings --write", p.returncode == 0, p.stdout.strip() or p.stderr.strip()))
            for scenario in ("AC15", "AC16", "AC17"):
                log = (t / f"{scenario}-{int(control)}.log").as_posix()
                prompt = render_spawn_prompt(log) if scenario == "AC16" else render_workflow_prompt(
                    2 if scenario == "AC17" else 1, log)
                lines, stream, why = run_live_session(claude, repo, prompt, log)
                if why:
                    checks.append((scenario, arm, False, why))
                    continue
                if scenario == "AC15":
                    peak, names = derive_peak(lines)
                    ok = peak >= 3 if control else peak <= LIVE_LIMIT and len(names) == 4
                    checks.append((scenario, arm, ok, f"peak {peak} over {len(names)} stamp(s)"))
                elif scenario == "AC16":
                    peak, names = derive_peak(lines)
                    errors = read_tool_errors(stream)
                    ok = (len(names) == 3 and peak >= 3) if control else (peak <= LIVE_LIMIT and len(names) == 2 and errors >= 1)
                    checks.append((scenario, arm, ok, f"peak {peak} · {len(names)} stamped · {errors} tool error(s)"))
                else:
                    peaks = [derive_peak(lines, f"r{r}-")[0] for r in (1, 2)]
                    total = derive_peak(lines)[0]
                    ok = True if control else all(pk <= LIVE_LIMIT for pk in peaks)
                    checks.append((scenario, arm, ok, f"run peaks {peaks} · the session's total peak {total}, printed and not asserted"))
    finally:
        remove_repo(t)
    asserted, wrong = print_checks("live", checks)
    print(f"policy-live: {asserted} check(s) · {wrong} wrong")
    return 1 if wrong or not asserted else 0


# ---- a pass-leg run and an inline red fix, end to end (TOOL-aNimbleMend-12) ---------------------

PASS_LANE_CASES = ("pass-and-lane-adopter", "pass-and-lane-gov")
PASS_LANE_KITS = ("policy", "run-gates", "agent-cap", "memory-tree")  # registry ids; their `requires` join them
PASS_LANE_LEG = "planted pass leg"
# The planted leg's program: red exactly while the product file, its one argument, holds BROKEN.
PASS_LANE_PROGRAM = "import sys; sys.exit('BROKEN' in open(sys.argv[1], encoding='utf-8').read())"
# The gov case's build, unit and product file under the tool root: this build's folder, which the clone holds.
PASS_LANE_GOV = ("aNimbleMend", "TOOL-aNimbleMend-12", "planted-pass-leg.txt")
# What the flow runs, each a (kit home, file) pair `resolve_kit_dir` locates in the target: by a receipt
# row in the adopter, by the probe beside the clone's own policy kit in gov. No path is spelled here.
PASS_LANE_FILES = {"adapter": ("run-gates", "pass-legs.sh"), "hook": ("hooks", "scratch-guard.js"),
                   "records": ("memory-tree", "build_records.py"), "grader": ("memory-tree", "routed_commits.py"),
                   "policy": (KIT.name, "policy.py")}
LANE_KEY, LEGS_KEY = "bar.inline-red-fixes", "pass.fast-legs"
PASS_JOIN = re.compile(r"(\d+) fix commit\(s\) · (\d+) record\(s\) · (\d+) owed")
PASS_LEGS_CONST = re.compile(r"^const PASS_LEGS = '([^']*)'", re.M)  # the harness template's spelling of the adapter call


def build_pass_lane_target(name, gov):
    """The target of one `pass-and-lane-` case (TOOL-aNimbleMend-12 S2, S3), on `main` with no remote, so
    local main is the landed revision every policy reader takes. -> {root, roots, product, manifest,
    build, unit, memroot, mirror, and one repo-relative path per PASS_LANE_FILES key}; the caller removes
    `roots`. RuntimeError naming what the tree lacks or which step refused, nothing left behind.

    `gov`: `build_source_snapshot`'s clone of the tree under test, every remote removed and `main` set to
    its HEAD, with gov's own conf, role index and policy file; each file is found under the tool root.

    Else the adopter: `build_install_target` with PASS_LANE_KITS' closure and one `apply` through
    `run_govkit`, each file found through its receipt row, then what an adopter writes by hand, committed:
    `ROUTED_PATHS` and a `ROUTED_COMMIT_CUTOFF` before every fixture commit in the conf, the leg-manifest
    key left blank as installed so the grader and the write gate take their fallback (TOOL-aNimbleMend-15);
    one build folder holding one spec whose id opens with the conf's first family; a leg manifest of one
    row carrying no pass-leg field, since `build_install_target` strips the `[gate_runner]` seed and the
    deployer then orders the legs and emits no manifest; and `src/app.txt` holding `ok`, committed under
    the unit's id, as the commit grader asks of a product path."""
    top, troot, roots = derive_source_top(), budgets.derive_tool_root(), []
    try:
        if gov:
            t = build_source_snapshot(top)
            roots.append(t)
            for remote in run_fixture_git(t, "remote").split():
                run_fixture_git(t, "remote", "remove", remote)
            run_fixture_git(t, "checkout", "-q", "-B", "main")
        else:
            ids, missed = derive_requires_closure(list(PASS_LANE_KITS))
            if missed:
                raise RuntimeError("; ".join(missed))
            t, s = build_install_target(name, ids)
            roots += [t, s]
            rc, out = run_govkit(s, top, "apply", "--target", t.as_posix(), "--kits", ",".join(ids))
            if rc:
                raise RuntimeError(f"the deployer's apply --kits {','.join(ids)} exited {rc}, so nothing was "
                                   f"installed to grade: {out.strip()[-600:]}")
        # the clone probes from its own policy kit; the adopter's root holds no kit, so only a receipt row answers
        here, found = (t / troot / KIT.name if gov else t).absolute(), {}
        for k, (home, anchor) in PASS_LANE_FILES.items():
            try:
                found[k] = (resolve_kit_dir(home, anchor, here) / anchor).relative_to(t.absolute()).as_posix()
            except (LookupError, ValueError) as exc:
                raise RuntimeError(f"the target holds no {anchor} of the {home} kit, so the flow has no such step "
                                   f"to run: {exc}") from None
        conf_path = t / ".memory-tree.conf"
        conf = load_tree_lib().parse_conf(conf_path.read_bytes().decode("utf-8").replace("\r\n", "\n"), {})
        memroot = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
        # the adapter's own rule: the manifest is its kit directory's sibling
        manifest = posixpath.join(posixpath.dirname(posixpath.dirname(found["adapter"])), "gate-legs.json")
        if gov:
            build, unit, product = PASS_LANE_GOV[0], PASS_LANE_GOV[1], f"{troot}/{PASS_LANE_GOV[2]}"
            if not (t / memroot / "builds" / build).is_dir():
                raise RuntimeError(f"the clone holds no {memroot}/builds/{build}/, the build folder the record door writes in")
        else:
            family = next((p.split(":", 1)[-1] for p in (conf.get("FAMILIES") or "").split()), None)
            if not family:
                raise RuntimeError("the installed .memory-tree.conf declares no FAMILIES, so no unit id can be spelled")
            build, unit, product = "tPassLane", f"{family}-tPassLane-1", "src/app.txt"
            # no leg-manifest key (TOOL-aNimbleMend-15 S7): the installed conf ships it blank, and the
            # grader and the write gate each fall back to the manifest beside the run-gates kit
            conf_path.write_bytes(conf_path.read_bytes() + '\nROUTED_PATHS="src/"\n'
                                  'ROUTED_COMMIT_CUTOFF="2001-01-01"\n'.encode("utf-8"))
            write_case_file(t, f"{memroot}/builds/{build}/spec/2026-01-01-spec-{unit}.md", f"# {unit} — a unit\n\n"
                            "**Status:** INPROGRESS · rev-1 · 2026-01-01 · node a · Tier-2 · base 0123abcd\n")
            write_case_file(t, manifest, json.dumps([{"name": "an adopter leg", "argv": ["python", "-c", "pass"],
                                                      "chunk": "product", "subject": "repo", "ceiling": 60}], indent=2) + "\n")
            run_fixture_git(t, "branch", "-M", "main")
            for rel, text, why in ((None, None, "the install, and what its adopter writes by hand"),
                                   (product, "ok\n", f"{unit}: the product file")):
                if rel:
                    write_case_file(t, rel, text)
                run_fixture_git(t, "add", "-A")
                run_fixture_git(t, "commit", "-q", "-m", why)
    except BaseException:
        for d in roots:
            remove_repo(d)
        raise
    return {"root": t, "roots": roots, "product": product, "manifest": manifest, "build": build, "unit": unit,
            "memroot": memroot, "mirror": Path(t, *MIRROR_FILE).is_file(), **found}


def write_planted_leg(t, manifest, product):
    """The leg manifest of target `t` with the pass-leg field dropped from every row and one row
    appended that carries it (TOOL-aNimbleMend-12 F2): PASS_LANE_LEG, red exactly while `product`
    holds BROKEN, with no `guard`, so it runs on every diff. Re-dumped whole: the file is a fixture's."""
    rows = [{k: v for k, v in r.items() if k != "pass_leg"}
            for r in json.loads(Path(t, manifest).read_text(encoding="utf-8"))]
    rows.append({"name": PASS_LANE_LEG, "argv": ["python", "-c", PASS_LANE_PROGRAM, product], "chunk": "product",
                 "subject": "repo", "ceiling": 60, "pass_leg": True})
    write_case_file(t, manifest, json.dumps(rows, indent=2, ensure_ascii=False) + "\n")


def write_lane_key(case, text, why):
    """One key flip of a `pass-and-lane-` case: `text` as the target's policy file (None: no file),
    committed on `main` in a commit touching it alone; then, where the target carries a policy mirror,
    `policy.py mirror --write` and a second commit of the mirror, the two-commit order
    TOOL-aNimbleMend-1's rollout states, so no read is refused for a stale mirror. RuntimeError where
    the render refuses."""
    t = case["root"]
    if text is None:
        Path(t, *POLICY_FILE).unlink(missing_ok=True)
    else:
        write_policy(t, text)
    run_fixture_git(t, "add", "-A")
    run_fixture_git(t, "commit", "-q", "-m", why)
    if case["mirror"]:
        rc, out = run_case_argv(t, [sys.executable, case["policy"], "mirror", "--write"])
        if rc:
            raise RuntimeError(f"policy.py mirror --write after {why} exited {rc}: {render_said(out, 'policy:')}")
        run_fixture_git(t, "add", "-A")
        run_fixture_git(t, "commit", "-q", "--allow-empty", "-m", f"the mirror, after {why}")


def run_pass_lane_case(name):
    """`pass-and-lane-adopter` and `pass-and-lane-gov` (TOOL-aNimbleMend-12): one pass-leg run and one
    inline red fix in the order a build runs them, in `build_pass_lane_target`'s target, one check line
    per step. A pass commit breaks the planted leg and the adapter records it red; the write gate, which
    refused the product write while no red was open (that stderr is R0), admits it under the red-fix
    lane; with `bar.inline-red-fixes` off the refusal is R0 again; the fix commit carries `Red-fix:`
    beside `Pass: none` and is inside the lane's limits; the adapter reads the leg green and the gate
    refuses with R0; the record door writes the fix's record and the join counts one fix commit and one
    record above its first reading, none owed; and with `pass.fast-legs` off the adapter exits 0,
    printing nothing, with the run record and the gate ledger hashing as before. The adopter adds the
    adapter's empty-list line before any row carries the field, and the commit grader over the pushed
    range: `1 red-fix` with the lane on, the fix commit `names no unit` with it off. The gov case adds
    the harness template's `PASS_LEGS` naming the invocation the steps run, and the gate refusing a
    role that declares no product write while the red is open.

    Every adapter call runs with each inherited `GATE_` name dropped, a `GATE_TURNSTILE_DIR` of its own
    and `GATE_REGEN_CHECK=0`: the runner's freshness preflight refuses a pass-leg field the derivation
    rule did not write, and the planted row is typed. WHAT IT DOES NOT CHECK: any arm a building unit
    owns; one of gov's real legs red; the harness, or a role agent's refusal at the hooks; the
    derivation's own list; the runner's preflight; that the unchanged path kept the base commit's bytes,
    since each comparison is between two outputs of the built tree; and the commit grader over gov's
    own history. A missing deployer, a refused install, or a step whose subject the tree lacks is a
    WRONG naming it. -> (assertions, wrong)."""
    gov = name == PASS_LANE_CASES[1]
    checks, kept, case, ts = [], {}, None, None
    try:
        case = build_pass_lane_target(name, gov)
        ts = Path(tempfile.mkdtemp(prefix="pol-"))
        t, leg, product, unit = case["root"], PASS_LANE_LEG, case["product"], case["unit"]
        trailer = load_tree_lib().RED_FIX_TRAILER
        git_dir = Path(run_fixture_git(t, "rev-parse", "--absolute-git-dir"))
        files = (git_dir / "gate-pass-legs.txt", git_dir / "gate-ledger.tsv")  # the run record, the gate ledger
        env = {k: v for k, v in os.environ.items() if not k.startswith("GATE_") and k not in policy.GIT_ENV_LEAKS}
        env.update(GATE_TURNSTILE_DIR=ts.as_posix(), GATE_REGEN_CHECK="0")
        bash = resolve_bash((t / case["adapter"]).as_posix())
        if bash is None:
            raise RuntimeError("no bash on PATH can see the adapter: set GOV_BASH")

        def run_pass_adapter(base):
            """`bash <adapter> --base <base>` in the target -> (exit, stdout, stderr), CR stripped."""
            p = subprocess.run([bash, case["adapter"], "--base", base], cwd=t, env=env, capture_output=True,
                               text=True, encoding="utf-8", errors="replace")
            return p.returncode, p.stdout.replace("\r", ""), p.stderr.replace("\r", "")

        def read_lane_status():
            """-> (the planted leg's status in the run record, its status in the gate ledger)."""
            rows = [[ln.split("\t") for ln in (policy.read_text_or_none(f) or "").splitlines()] for f in files]
            return (next((f[2] for f in rows[0] if f[:2] == ["leg", leg] and len(f) > 2), "no leg line"),
                    next((f[2] for f in rows[1] if f[0] == leg and len(f) > 2), "no row"))

        def read_lane_hashes():
            """-> the sha256 of the run record and of the gate ledger, None for a file that is absent."""
            return [hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else None for f in files]

        def write_lane_commit(why, *more):
            """Everything in the target committed under `why` and each further paragraph -> its sha."""
            run_fixture_git(t, "add", "-A", "--sparse")  # the snapshot is sparse over memory/builds/ (TOOL-dQuietDisk-8)
            run_fixture_git(t, "commit", "-q", "-m", why, *(a for m in more for a in ("-m", m)))
            return run_fixture_git(t, "rev-parse", "HEAD")

        def check_product_write(scenario, what, want, agent=None):
            """P, the product write: a `Write` of the product file from a session with no orientation
            card, the main loop unless `agent` names a role -> the write gate's check line."""
            payload = {"tool_name": "Write", "cwd": t.as_posix(), "session_id": "pass-lane-no-card",
                       "tool_input": {"file_path": (t / product).as_posix(), "content": "ok\n"}}
            return check_hook_call(scenario, what, t / case["hook"], dict(payload, agent_type=agent) if agent else payload,
                                   want, cwd=t)

        if gov:  # g1: the command a main loop is told to run is the command the steps below run
            anchor, here = "unattended-build.template.js", (t / budgets.derive_tool_root() / KIT.name).absolute()
            template = (resolve_kit_dir("workflows", anchor, here) / anchor).relative_to(t.absolute()).as_posix()
            said = PASS_LEGS_CONST.search(policy.read_text_or_none(t / template) or "")
            argv = said[1].replace("{{TOOL_ROOT}}", budgets.derive_tool_root() + "/").split() if said else []
            # TOOL-aNimbleMend-15 S13: the parent hands the command out with NO base; the unit harness
            # appends the commit its builder started from, since a pass can make more than one commit.
            checks.append(("setup", f"g1 · PASS_LEGS in {template} names bash and the adapter under the tool root, and no base",
                           argv == ["bash", case["adapter"]],
                           said[0] if said else "no PASS_LEGS constant reads there"))
        else:
            rc, out, err = run_pass_adapter("HEAD")
            checks.append(("install", "step 1 · before any row carries the field the adapter exits 0 with its empty-list line",
                           rc == 0 and "pass-legs: 0 legs declared, nothing ran" in out.splitlines(),
                           f"exit {rc} · {render_said(out + err, 'pass-legs:')!r}"))
        write_planted_leg(t, case["manifest"], product)
        write_case_file(t, product, "ok\n")
        write_lane_commit(f"{unit}: plant the pass leg")
        _rc, out = run_case_argv(t, [sys.executable, case["records"], "join", "red-fix"])
        before = PASS_JOIN.search(out)
        checks.append(check_product_write("on", "step 2 · the gate refuses the product write while no red is open",
                                          lambda rc, err: rc == 2 and bool(kept.setdefault("R0", err))))
        r0 = kept.get("R0", "")
        size = len(r0.encode("utf-8"))
        write_case_file(t, product, "BROKEN\n")
        passed = write_lane_commit(f"{unit}: the pass, which breaks the planted leg")
        rc, out, _err = run_pass_adapter("HEAD~1")
        seen = read_lane_status()
        red_line = render_said(out, "GATE FAIL").strip() or f"{leg} failed"
        checks.append(("on", "step 3 · over the pass commit the adapter exits 1, its run record reads the planted leg "
                       "`fail` and the gate ledger holds it red", rc == 1 and seen == ("fail", "fail"),
                       f"exit {rc} · run record {seen[0]} · ledger {seen[1]}"))
        checks.append(check_product_write("on", f"step 4 · the gate admits the product write with one witness line naming "
                                          f"{leg} and {trailer}:", lambda rc, err: rc == 0 and leg in err
                                          and f"{trailer}:" in err and len(err.strip().splitlines()) == 1))
        if gov:  # g2: the lane admits the main loop and a product role, never a role that may not write product
            roles = json.loads((t / ".claude" / "roles.json").read_text(encoding="utf-8")).get("roles") or {}
            role = next((n for n, r in roles.items() if r.get("agent") is True and r.get("writes") != "product"), None)
            checks.append(check_product_write("on", f"g2 · the gate refuses {role}, a role declaring no product write, while "
                                              "the red is open", lambda rc, err: bool(role) and rc == 2, agent=role or "none"))
        base = policy.read_text_or_none(Path(t, *POLICY_FILE))
        # ponytail: the key's table is appended whole; a policy file already holding [bar] or [pass]
        # would need the key set in place, and neither gov's nor the scaffold holds one
        render_off = lambda key: (base or "") + '\n[{}]\n{} = "off"\n'.format(*key.split(".", 1))  # noqa: E731
        write_lane_key(case, render_off(LANE_KEY), "the lane key off")
        checks.append(check_product_write("lane-off", f"step 5 · with {LANE_KEY} off and the red open the gate refuses, its "
                                          f"stderr equal to R0 over the same {size} byte(s)",
                                          lambda rc, err: rc == 2 and bool(r0) and err == r0))
        write_lane_key(case, base, "the lane key's removal")
        write_case_file(t, product, "ok\n")
        fix = write_lane_commit("fix: the product file reads ok again", f"{trailer}: {leg}\nPass: none")
        rc, out = run_case_argv(t, [sys.executable, case["grader"], "--red-fix-limits", "HEAD"])
        checks.append(("on", f"step 6 · the limits verb exits 0 over the fix commit, which carries `{trailer}: {leg}` "
                       "beside `Pass: none` and no unit id", rc == 0, f"exit {rc} · {render_said(out, 'red-fix limits')}"))
        rc, _out, _err = run_pass_adapter("HEAD~1")
        seen = read_lane_status()
        checks.append(("on", "step 7 · over the fix commit the adapter exits 0 and its run record reads the planted leg `ok`",
                       rc == 0 and seen[0] == "ok", f"exit {rc} · run record {seen[0]} · ledger {seen[1]}"))
        checks.append(check_product_write("on", f"step 8 · the lane closed with the red: the gate refuses, its stderr equal "
                                          f"to R0 over the same {size} byte(s)", lambda rc, err: rc == 2 and bool(r0) and err == r0))
        folder = t / case["memroot"] / "builds" / case["build"] / "build"
        held = set(folder.glob("*-red-fix-*.md"))
        rc, out = run_case_argv(t, [sys.executable, case["records"], "new", "red-fix", "--build", case["build"], "--unit", unit,
                                    "--leg", leg, "--red-line", red_line, "--commit", fix])
        new = sorted(p.name for p in set(folder.glob("*-red-fix-*.md")) - held)
        checks.append(("on", "step 9 · the record door exits 0 for the fix commit and writes one red-fix record in the "
                       "build folder", rc == 0 and len(new) == 1, f"exit {rc} · {', '.join(new) or render_said(out, 'refused')}"))
        write_lane_commit("the red-fix record")
        rc, out = run_case_argv(t, [sys.executable, case["records"], "join", "red-fix"])
        after = PASS_JOIN.search(out)
        checks.append(("on", "step 10 · the join exits 0 with one fix commit and one record above its step 2 reading, and 0 owed",
                       rc == 0 and bool(before and after) and [int(n) for n in after.groups()]
                       == [int(before[1]) + 1, int(before[2]) + 1, 0],
                       f"exit {rc} · {render_said(out, 'fix commit(s)')} · step 2 read {before[0] if before else 'no summary'}"))
        if not gov:  # the grader's other half grades a whole history, so gov's own is the close's bar's to grade
            rc, out = run_case_argv(t, [sys.executable, case["grader"]], env={"GATE_PUSH_BASE": passed})
            head = render_said(out, ": RANGE ")
            checks.append(("on", "step 11 · over the range pushed since the pass commit the grader's summary holds `1 red-fix` "
                           "and no violation line names the fix commit", ": RANGE " in head and " · 1 red-fix · " in head
                           and not any(ln.startswith(f"  {fix[:8]} ") for ln in out.splitlines()), f"exit {rc} · {head}"))
            write_lane_key(case, render_off(LANE_KEY), "the lane key off, after the fix")
            rc, out = run_case_argv(t, [sys.executable, case["grader"]], env={"GATE_PUSH_BASE": passed})
            listed = next((ln.strip() for ln in out.splitlines() if ln.startswith(f"  {fix[:8]} ")), "no line names the fix commit")
            checks.append(("lane-off", f"step 12 · with {LANE_KEY} off the grader lists the fix commit as `names no unit`",
                           listed.endswith("names no unit"), f"exit {rc} · {listed}"))
        write_lane_key(case, render_off(LEGS_KEY), "the pass-leg key off")
        hashes = read_lane_hashes()
        rc, out, err = run_pass_adapter("HEAD~1")
        checks.append(("legs-off", f"step 13 · with {LEGS_KEY} off the adapter exits 0 and prints nothing, as built, and the "
                       "run record and the gate ledger each hash as before the call",
                       rc == 0 and not (out + err).strip() and None not in hashes and read_lane_hashes() == hashes,
                       f"exit {rc} · {len((out + err).strip().splitlines())} line(s) printed · run record "
                       f"{str(hashes[0])[:12]} · ledger {str(hashes[1])[:12]}, each " +
                       ("unchanged" if read_lane_hashes() == hashes else "CHANGED or absent")))
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the flow's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    except (RuntimeError, OSError, ValueError, LookupError, ImportError) as exc:
        checks.append((name, "the flow", False, f"{type(exc).__name__}: {exc}"))
    finally:
        for d in [*(case["roots"] if case else ()), *([ts] if ts else ())]:
            remove_repo(d)
    return print_checks(name, checks)


# ---- the named presets' cases (KICK-dKeptSession-1) ------------------------------------------------

def set_preset_block(text, name, edit):
    """The store's `text` with the `[preset.<name>]` table's body passed through `edit`."""
    head = f"\n[preset.{name}]\n"
    at = text.index(head) + len(head)
    end = text.find("\n[", at)
    end = len(text) if end < 0 else end + 1
    return text[:at] + edit(text[at:end]) + text[end:]


def render_fifth_preset(text):
    """The store's `text` with a fifth table, the default preset's keys under a name the `preset` row lacks."""
    body = []
    set_preset_block(text, presets.derive_default_preset(policy.load_catalogue(KIT))[0], lambda b: body.append(b) or b)
    return text.rstrip("\n") + "\n\n[preset.extra]\n" + body[0]


# Each `presets-complete` plant (AC2) and the `presets-pairs` store plant (AC3): (edit of the store's
# text, the preset and the key its finding must name, a needle of its why).
PRESET_PLANTS = {
    "key-cut": (lambda t: set_preset_block(t, "strict", lambda b: re.sub(r'(?m)^"hooks\.bypass" = .*\n', "", b)),
                "strict", "hooks.bypass", "lacks"),
    "value-refused": (lambda t: set_preset_block(t, "guarded", lambda b: re.sub(
        r'(?m)^"hooks\.bypass" = .*$', '"hooks.bypass" = "maybe"', b)), "guarded", "hooks.bypass", "maybe"),
    "default-moved": (lambda t: set_preset_block(t, "standard", lambda b: re.sub(
        r'(?m)^"leases\.expiry-hours" = .*$', '"leases.expiry-hours" = 25', b)), "standard", "leases.expiry-hours",
        "is not the row's default"),
    "fifth-table": (render_fifth_preset, "extra", "preset", "`of` lacks"),
}
PAIR_PLANT = (lambda t: set_preset_block(t, "velocity", lambda b: re.sub(
    r'(?m)^"review\.design\.round-count" = .*$', '"review.design.round-count" = 5', b)),
    "velocity", "review.design.round-count", "review.max-rounds")


def check_store_plant(scenario, repo, kit, plant):
    """`plant` written over the kit copy's store, `arm_presets` run, then the store put back and run
    again -> the two checks: red naming the plant's preset and key, then green. A plant whose preset is
    None names a place of the store's own lists, its key spelled whole."""
    edit, name, key, needle = plant
    at = key if name is None else f"preset.{name} · {key}"
    store = kit / presets.STORE
    shipped = store.read_bytes()
    write_edit(store, edit)
    _v, findings = run_arm(ARM["arm_presets"], repo, kit)
    hit = any(k == at and needle in why for k, why in findings)
    store.write_bytes(shipped)
    verdict, clean = run_arm(ARM["arm_presets"], repo, kit)
    seen = "; ".join(f"{k}: {w}" for k, w in findings) or "no finding"
    return [(scenario, f"arm_presets names {at}", hit, seen),
            (scenario + ", unplanted", "arm_presets", not clean, "; ".join(f"{k}: {w}" for k, w in clean) or verdict)]


def build_presets_repo(rows):
    """`build_repo`'s repository with this kit's store copied beside its catalogue, and the three
    modules `presets.py check` runs on there."""
    repo, kit = build_repo(rows)
    for name in (presets.STORE, "presets.py", "policy.py", "budgets.py"):
        (kit / name).write_bytes((KIT / name).read_bytes().replace(b"\r\n", b"\n"))
    return repo, kit


def run_presets_complete(name):
    """`presets-complete` (AC2): each plant of PRESET_PLANTS on a copy of the shipped store reds
    `arm_presets` naming its preset and key, and the copy put back is green. The repository holds no
    loop kit, so the load halves announce."""
    repo, kit = build_presets_repo(policy.load_catalogue(KIT))
    try:
        checks = [c for plant, p in PRESET_PLANTS.items() for c in check_store_plant(plant, repo, kit, p)]
    finally:
        remove_repo(repo)
    return print_checks(name, checks)


def run_presets_derived(name):
    """`presets-derived` (KICK-dKeptSession-33 AC2): five plants on a copy of the shipped store, each
    red in `arm_presets` naming its place, the copy put back green: `5` on the census's first cap in
    `strict`, a row the store leaves unassigned; `velocity`'s `maintain.fixes` set to the one member
    equal to its row's derived text; `review.test` cut from `guarded`, a stage key the other presets
    assign; `hooks.bypass`, a row whose default is literal, added to `literal`; and `standard`'s
    `review.build` set to `off`, the default preset off the member its row's text names for that stage
    (KICK-dKeptSession-56 AC6). The repository holds no loop kit, so the load halves announce."""
    rows = policy.load_catalogue(KIT)
    cap = next(iter(budgets.read_cap_census(KIT)))
    text = policy.read_catalogue_row(("maintain", "fixes"), rows)["default"]["derived"]
    plants = {
        "budget-cap": (lambda t: set_preset_block(t, "strict", lambda b: policy.render_toml_value(
            policy.render_dotted(("budgets", cap))) + " = 5\n" + b), "strict", policy.render_dotted(("budgets", cap)),
            "not a presettable key"),
        "derived-text": (lambda t: set_preset_block(t, "velocity", lambda b: re.sub(
            r'(?m)^"maintain\.fixes" = .*$', lambda _m: '"maintain.fixes" = ' + policy.render_toml_value([text]), b)),
            "velocity", "maintain.fixes", "derived default text"),
        "stage-cut": (lambda t: set_preset_block(t, "guarded", lambda b: re.sub(r'(?m)^"review\.test" = .*\n', "", b)),
                      "guarded", "review.test", "lacks this key"),
        "literal-widened": (lambda t: re.sub(r'(?m)^literal = \[', 'literal = ["hooks.bypass", ', t),
                            None, "literal · hooks.bypass", "names no catalogue row"),
        # KICK-dKeptSession-56 AC6: the default preset's stage key off the member its row's text names for
        # that stage, `owed` for build, which `check_value` alone admits
        "stage-default": (lambda t: set_preset_block(t, "standard", lambda b: re.sub(
            r'(?m)^"review\.build" = .*$', '"review.build" = "off"', b)), "standard", "review.build",
            "is not the row's default"),
    }
    repo, kit = build_presets_repo(rows)
    try:
        checks = [c for plant, p in plants.items() for c in check_store_plant(plant, repo, kit, p)]
    finally:
        remove_repo(repo)
    return print_checks(name, checks)


def run_presets_pairs(name):
    """`presets-pairs` (AC3, AC4): `velocity`'s `review.design.round-count` set past its
    `review.max-rounds` on a copy of the store reds `arm_presets` naming the pair and the preset, and
    `presets.py check` over that planted copy exits 1 naming `velocity` and both keys; and `policy.py
    check` over a file whose only revision sets the round count past `standard`'s ceiling exits 0
    valid, since the pair rules judge the store alone (§8 F10)."""
    edit, preset, key, needle = PAIR_PLANT
    repo, kit = build_presets_repo(policy.load_catalogue(KIT))
    try:
        checks = check_store_plant("velocity-pair", repo, kit, PAIR_PLANT)
        store = kit / presets.STORE
        shipped = store.read_bytes()
        write_edit(store, edit)
        checks.append(check_run("velocity-pair", "presets.py check", [sys.executable, str(kit / "presets.py"), "check"],
                                lambda rc, o, e: rc == 1 and any(f"preset.{preset} · {key}" in ln and needle in ln
                                                                 for ln in o.splitlines()), repo))
        store.write_bytes(shipped)
    finally:
        remove_repo(repo)
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    try:
        over = build_reader_repo(t / "over", 'preset = "standard"\nreview.design.round-count = 4\n')
        checks.append(check_get("override-past-ceiling", over, [], lambda rc, o, e: rc == 0 and "is valid" in o,
                                verb="check"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def run_presets_repo(name):
    """`presets-repo` (AC5): a `[presets.ours]` table extending `strict` with one override, named by
    `preset`, reads valid; committed alone extending `lax`, or setting a key presets never touch, it is
    refused naming the key; and a `[presets.strict]` table, a shipped name, is refused at its line
    naming `strict` (KICK-dKeptSession-44 S32, AC29)."""
    ours = 'preset = "ours"\n\n[presets.ours]\nextends = "{base}"\n{key} = {value}\n'
    cases = (("extends-strict", ours.format(base="strict", key='"leases.expiry-hours"', value="12"), 0, "is valid"),
             ("extends-lax", ours.format(base="lax", key='"leases.expiry-hours"', value="12"), 2, "presets.ours.extends"),
             ("never-key", ours.format(base="strict", key='"policy-file.guard"', value='"owner-only"'), 2,
              'presets.ours."policy-file.guard"'),
             ("shipped-name", ours.replace("ours", "strict").format(base="standard", key='"leases.expiry-hours"',
                                                                    value="12"), 2,
              f'{POLICY_REL}:3 · presets.strict: "strict" is a shipped preset'))
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        for scenario, text, want, needle in cases:
            repo = build_reader_repo(t / scenario, text)
            checks.append(check_get(scenario, repo, [], lambda rc, o, e, want=want, needle=needle: rc == want and (
                needle in o if want == 0 else e.startswith(f"policy: refused · {POLICY_REL}:") and needle in e), verb="check"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def run_role_models(name):
    """`role-models` (TOOL-dWellOiledMachine-54 AC6): a file setting `roles.harness.gov-builder` to `claude-code`
    and `codex` with no `roles.model.gov-builder.codex`, and no `presets` table, is refused at line 1 naming the
    set, `codex` and the key to set; with `roles.model.gov-builder.codex = "gpt-5"` it is valid."""
    two = 'roles.harness.gov-builder = ["claude-code", "codex"]\n'
    cases = (("no-model", two, 2, f"{POLICY_REL}:1 · roles.harness.gov-builder: roles.harness.gov-builder names codex, "
                                  "which has no model for gov-builder; set roles.model.gov-builder.codex"),
             ("model-set", two + 'roles.model.gov-builder.codex = "gpt-5"\n', 0, "is valid"))
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        for scenario, text, want, needle in cases:
            repo = build_reader_repo(t / scenario, text)
            checks.append(check_get(scenario, repo, [], lambda rc, o, e, want=want, needle=needle: rc == want and (
                needle in o if want == 0 else needle in e), verb="check"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def derive_preset_overrides(name, n):
    """`n` top-level dotted assignments, each moving one key of the shipped preset `name` off its value
    to another member of the key's closed list, sorted by key, no key a prefix of another; fewer
    where the store holds fewer such keys."""
    rows = policy.load_catalogue(KIT)
    assignment = presets.derive_preset_assignment(name, presets.load_presets(KIT), None, rows)
    out, held = [], []
    for path in sorted(assignment, key=policy.render_dotted):
        allowed = policy.read_catalogue_row(path, rows).get("allowed")
        members = allowed if isinstance(allowed, list) else allowed.get("of", []) if allowed.get("type") == "enum" else []
        other = next((m for m in members if not presets.check_same_value(m, assignment[path])), None)
        if other is None or any(p[:len(path)] == path or path[:len(p)] == p for p in held):
            continue
        held.append(path)
        out.append(f"{policy.render_dotted(path)} = {policy.render_toml_value(other)}\n")
        if len(out) == n:
            break
    return out


def run_preset_diff(name):
    """`preset-diff` (KICK-dKeptSession-3 AC1, AC2): `policy.py preset --diff --rev HEAD` over a file
    naming `strict` and setting `hooks.bypass = "allowed"` prints the preset line and that one key
    line, and its `--line` form one line within PRESET_DIFF_LINE_CHARS bytes naming `strict` and
    `1 key(s) differ`; over a file declaring `[presets.ours]` over `strict` with its own
    `leases.expiry-hours` and naming it, `- preset — ours` and `- no key differs`; and over a file
    naming `strict` with PRESET_DIFF_LINES + 1 keys moved off it, `--section` prints
    PRESET_DIFF_LINES key lines and a `(+1)` line naming the verb. WHAT IT DOES NOT CHECK: a file
    naming no preset, which the map arms read, and the charter render, which the playbook kit's
    selftest reads."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        over = build_reader_repo(t / "over", 'preset = "strict"\n\n[hooks]\nbypass = "allowed"\n')
        ours = build_reader_repo(t / "ours", 'preset = "ours"\n\n[presets.ours]\nextends = "strict"\n'
                                             '"leases.expiry-hours" = 12\n')
        planted = derive_preset_overrides("strict", policy.PRESET_DIFF_LINES + 1)
        many = build_reader_repo(t / "many", 'preset = "strict"\n' + "".join(planted))
        diff = ["--diff", "--rev", "HEAD"]
        key_line = "- `hooks.bypass` — allowed (strict: refused)"
        checks += [
            check_get("strict-override", over, diff, lambda rc, o, e: rc == 0 and o.splitlines() == [
                "- preset — strict", key_line], verb="preset"),
            check_get("strict-override", over, ["--diff", "--line", "--rev", "HEAD"], lambda rc, o, e: rc == 0 and len(
                o.splitlines()) == 1 and len(o.splitlines()[0].encode("utf-8")) <= policy.PRESET_DIFF_LINE_CHARS
                and "strict" in o and "1 key(s) differ" in o, verb="preset"),
            check_get("declared-preset", ours, diff, lambda rc, o, e: rc == 0 and o.splitlines() == [
                "- preset — ours", "- no key differs"], verb="preset"),
            check_get(f"{len(planted)}-overrides", many, ["--diff", "--section", "--rev", "HEAD"],
                      lambda rc, o, e: rc == 0 and len(planted) == policy.PRESET_DIFF_LINES + 1
                      and sum(ln.startswith("- `") for ln in o.splitlines()) == policy.PRESET_DIFF_LINES
                      and o.splitlines()[-1] == f"- … (+1) — `{policy.PRESET_DIFF_VERB}`"
                      and all(len(ln) <= policy.PRESET_DIFF_LINE_CHARS for ln in o.splitlines()), verb="preset"),
        ]
    finally:
        remove_repo(t)
    return print_checks(name, checks)


def run_scaffold_preset(name):
    """`scaffold-preset` (KICK-dKeptSession-32 S3, AC1, AC2): per shipped preset, the stdout of this
    kit's `policy.py scaffold --preset <name>`, exit 0 and nothing on stderr, committed as the policy
    file of a `build_reader_repo` repository on `main`. There this kit's `policy.py get <key>
    --explain`, for every key the preset's assignment holds, must exit 0 printing the assignment's
    value as `get` spells it and `· preset · preset <name> at ` on stderr, so no literal the scaffold
    writes beats the preset it names; and `policy.py preset --diff` must print `- no key differs`.
    The presets run concurrently, one repository each. A store holding no preset, or a preset
    assigning no key, is a WRONG, never a pass. WHAT IT DOES NOT CHECK: a scaffold naming no preset,
    a repository's declared preset, and the adopter's write of the file, which `adopter-fresh-target`
    and `intake-preset` read."""
    import concurrent.futures
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []

    def check_preset_scaffold(preset):
        held = {}
        made = check_run(preset, f"policy.py scaffold --preset {preset} exits 0 printing the file",
                         [sys.executable, str(KIT / "policy.py"), "scaffold", "--preset", preset],
                         lambda rc, o, e: held.update(text=o) is None and rc == 0 and bool(o) and not e.strip())
        if not made[2]:
            return [made]
        repo = build_reader_repo(t / preset, held["text"])
        assignment = presets.derive_preset_assignment(preset, presets.load_presets(KIT), None)
        wrong = []
        for path, value in assignment.items():
            key = policy.render_dotted(path)
            want = [v if isinstance(v, str) else policy.render_toml_value(v)
                    for v in (value if isinstance(value, list) else [value])]
            got = check_get(preset, repo, [key, "--explain"], lambda rc, o, e, want=want, key=key: rc == 0 and
                            o.splitlines() == want and f"policy: {key} · preset · preset {preset} at " in e)
            if not got[2]:
                wrong.append(f"{key}: {got[3]}")
        reads = (preset, f"get <key> --explain reads each of the {len(assignment)} assigned key(s) from the preset",
                 bool(assignment) and not wrong, "; ".join(wrong[:3]) or (f"{len(assignment)} read from preset {preset}"
                                                                         if assignment else "a population of 0"))
        diff = check_get(preset, repo, ["--diff"], lambda rc, o, e: rc == 0 and o.splitlines() == [
            f"- preset — {preset}", "- no key differs"], verb="preset")
        return [made, reads, diff]

    try:
        store = presets.load_presets(KIT)
        shipped = list(store.get("preset") or {}) if isinstance(store.get("preset"), dict) else []
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            for got in pool.map(check_preset_scaffold, shipped):
                checks += got
        if not shipped:
            checks.append(("store", "the shipped presets", False, f"{presets.STORE} holds no [preset.<name>] table"))
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


CORE_FLOW_POINT ="point.flow.release"  # the release slot `build.closes = after-release-verifies` selects


def build_core_only_repo(t):
    """A repository at `t` holding this kit's files, the loop kit whole, the memory-tree modules its
    guard's slug grammar reaches and the playbook kit's `layers.toml` at their own paths under the tool
    root, committed on main, the register copy's core rows declaring no CORE_FLOW_POINT. -> (repo, kit copy)."""
    repo = t / "core"
    prefix = (policy.run_git(KIT, "rev-parse", "--show-prefix") or "").strip()  # derived, never spelled
    kit = repo / prefix if prefix else repo
    kit.mkdir(parents=True)
    for p in KIT.iterdir():
        if p.is_file() and p.suffix in (".py", ".toml", ".txt"):
            (kit / p.name).write_bytes(p.read_bytes())
    loop = policy.resolve_kit_dir("loop", "guard.py", KIT)
    shutil.copytree(loop, kit.parent / loop.name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for rel, body in derive_tree_files("id_grammar").items():
        write_case_file(repo, rel, body)
    layers = policy.resolve_kit_dir("playbook", "layers.toml", loop) / "layers.toml"
    register = kit.parent / layers.parent.name / layers.name
    register.parent.mkdir()
    register.write_bytes(re.sub(rb'(?m)^(declares = \[.*?)"%s", ' % CORE_FLOW_POINT.encode(), rb"\1", layers.read_bytes()))
    run_fixture_git(repo, "init", "-q")
    run_fixture_git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "a core-only register")
    return repo, kit


def load_absent_by_key(name, table, presets=None, here=KIT, top="."):
    """`absent-by-key`: a loader refusing every key a `[[selects]]` row names, whatever its value."""
    keys = {k for k, _v in read_selects(policy.resolve_kit_dir("loop", "guard.py", here))}
    assignment = presets_module.derive_preset_assignment(name, presets, table)
    return presets_module.Load(assignment, [(policy.render_dotted(k), v, "planted: its key is a [[selects]] key")
                                            for k, v in assignment.items() if policy.render_dotted(k) in keys], [])


def load_accept_all(name, table, presets=None, here=KIT, top="."):
    """`accept-all`: a loader admitting every value."""
    return presets_module.Load(presets_module.derive_preset_assignment(name, presets, table), [], [])


presets_module = presets  # the plants' own parameter shadows the module's name


def run_presets_core_only(name):
    """`presets-core-only` (AC6, AC7): in a scratch tree whose register copy's core rows declare no
    CORE_FLOW_POINT, `presets.py load` exits 0 for a preset whose `build.closes` selects nothing and 2
    for one selecting the release slot, naming that key, its value and the point and no other key;
    `arm_presets` prints no finding there, its row-named half grading each preset's refused pair, and
    it reds the `absent-by-key` plant naming `standard` and the `accept-all` plant naming `strict`.
    Only `standard` and `strict` load here; the four loads over the shipped register are `policy
    check`'s, over the real tree (AC9)."""
    t = Path(tempfile.mkdtemp(prefix="pol-"))
    checks = []
    try:
        repo, kit = build_core_only_repo(t)
        store = presets.load_presets(kit)
        selects = {n: any(policy.render_dotted(k) == "build.closes" and v == "after-release-verifies"
                          for k, v in presets.derive_preset_assignment(n, store, None).items()) for n in store["preset"]}
        want = {n: selects[n] for n in ("standard", "strict")}

        def derive_load_check(refuses):
            def check_load(rc, o, e):
                said = [ln for ln in o.splitlines() if " · refused · " in ln]
                if not refuses:
                    return rc == 0 and not said and " · loaded · " in o
                return rc == 2 and len(said) == 1 and all(n in said[0] for n in (
                    "build.closes", "after-release-verifies", CORE_FLOW_POINT))
            return check_load
        argv = [sys.executable, str(kit / "presets.py"), "load"]
        checks += [check_run(f"register without {CORE_FLOW_POINT}", f"presets.py load {n}", argv + [n], derive_load_check(r), repo)
                   for n, r in want.items()]
        verdict, findings = run_arm(ARM["arm_presets"], repo, kit)
        graded = f"row-named half {sum(selects.values())} refused pair(s) graded"
        checks.append((f"register without {CORE_FLOW_POINT}", f"arm_presets unplanted, {graded}",
                       not findings and graded in verdict, "; ".join(f"{k}: {w}" for k, w in findings) or verdict))
        for plant, loader, preset in (("absent-by-key", load_absent_by_key, "standard"),
                                      ("accept-all", load_accept_all, "strict")):
            _v, findings = run_arm(Arm(plant, lambda r, k, loader=loader: arm_presets(r, k, loader), "finding"), repo, kit)
            checks.append((plant, f"arm_presets names preset.{preset} · build.closes",
                           any(k == f"preset.{preset} · build.closes" for k, _w in findings),
                           "; ".join(f"{k}: {w}" for k, w in findings) or "no finding"))
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    finally:
        remove_repo(t)
    return print_checks(name, checks)


# ---- the policy namespaces' purposes (KICK-dKeptSession-16) -------------------------------------

def run_purposes_case(name):
    """The outcome cases of `arm_purposes` (KICK-dKeptSession-16 S7). `purposes-new`, `purposes-listed`
    and `purposes-drain` run over `build_legacy_repo`'s copy, pushed to one bare remote, with the
    `unpurposed-namespaces` population seeded there by the factory's seed (KICK-dKeptSession-69 S6).
    `purposes-new`: the planted key's namespace, which no `[[namespace]]` row purposes and the seeded
    list lacks, is the arm's finding `declares no purpose`, and the arm is green with it removed.
    `purposes-listed`: every namespace the seeded list carries prints on the `awaiting review` line and
    the arm is green; over `build_repo`'s copy, which holds no registry, the arm prints the population
    `not graded`, every derived unpurposed namespace awaiting review, and is green. `purposes-drain`: a
    row given to a listed namespace makes the copy's `lists --check` exit 1 naming it stale, `lists
    --write` drains it alone, and `--check` then exits 0.
    `purposes-shape`: four planted `[[namespace]]` rows, one naming no namespace, a second row for a
    purposed namespace, an empty purpose and an unknown field, give `check_namespaces` four
    findings, one per row, and leave the `[[key]]` rows and each `[[key]]` arm's verdict as they were.
    `purposes-map-purpose`: `memory.map-purpose = "refuse"` committed at the landed revision prints
    the stand-in line naming `refuse` with the unplanted verdict; with no landed revision the NOTE
    line prints, the verdict the same again. Every case runs inside `read_import_state`'s hold, since
    the copy's ledger factory is imported here."""
    rows, checks = policy.load_catalogue(KIT), []

    def run_arm_quietly(repo, kit, arm=ARM["arm_purposes"]):
        """-> (verdict, findings, the lines the arm printed), its stdout held."""
        held = io.StringIO()
        with contextlib.redirect_stdout(held):
            verdict, findings = run_arm(arm, repo, kit)
        return verdict, findings, held.getvalue().replace("\r", "").split("\n")

    t = repo = None
    state = read_import_state()
    try:
        if name in ("purposes-new", "purposes-listed", "purposes-drain"):
            t = Path(tempfile.mkdtemp(prefix="pol-"))
            kit = build_legacy_repo(t, LEGACY_GATE, True, also=(policy.UNPURPOSED_POPULATION,))
            ll, reg = policy.read_legacy_registration(t / "r", kit, policy.UNPURPOSED_POPULATION)
            before = sorted(k[0] for k in ll.read_ledger(t / "r", reg)[0])
        if name == "purposes-new":
            cat = kit / policy.CATALOGUE
            saved = cat.read_bytes()
            key, needle = seed_namespace_new(t / "r", kit, rows)
            verdict, findings, _lines = run_arm_quietly(t / "r", kit)
            checks.append((f"the namespace {key}, unlisted", f"arm_purposes names {key} with '{needle}'",
                           any(k == key and needle in why for k, why in findings),
                           f"{verdict} · {'; '.join(f'{k}: {w}' for k, w in findings) or 'no finding'}"))
            cat.write_bytes(saved)
            verdict, findings, _lines = run_arm_quietly(t / "r", kit)
            checks.append(("put back", "arm_purposes green", not findings, f"{verdict} · findings {findings or 'none'}"))
            return print_checks(name, checks)
        if name == "purposes-drain":
            ns = before[0] if before else "(none listed)"
            write_edit(kit / policy.CATALOGUE, lambda s: s + f'\n[[namespace]]\nname = "{ns}"\npurpose = "A planted purpose."\n')
            rc, out = run_legacy_lists(kit, "--check")
            stale = f"  {ns}: stale: drain it with `lists --write`"
            checks.append((f"{ns} given a row", "lists --check", rc == 1 and stale in out.split("\n"),
                           f"exit {rc} · {render_said(out, f'  {ns}: ')}"))
            rc, out = run_legacy_lists(kit, "--write")
            after = sorted(k[0] for k in ll.read_ledger(t / "r", reg)[0])
            wrote = f"policy lists: wrote {policy.UNPURPOSED_LIST} · drained 1: {ns}"
            checks.append((f"{ns} given a row", "lists --write", rc == 0 and wrote in out.split("\n") and after == before[1:],
                           f"exit {rc} · {render_said(out, f'wrote {policy.UNPURPOSED_LIST}')} · {len(after)} of {len(before)} kept"))
            rc, out = run_legacy_lists(kit, "--check")
            checks.append(("after lists --write", "lists --check", rc == 0,
                           f"exit {rc} · {render_said(out, f'policy lists: {policy.UNPURPOSED_LIST} · ')}"))
            return print_checks(name, checks)

        def read_awaiting(lines):
            told = next((ln for ln in lines if ln.startswith("policy purposes: ") and " awaiting review · " in ln), "")
            return told, told.split(" awaiting review · ", 1)[1].split(", ") if told else []
        if name == "purposes-listed":
            verdict, findings, lines = run_arm_quietly(t / "r", kit)
            told, names = read_awaiting(lines)
            checks.append(("the seeded list", f"{len(before)} listed namespace(s) printed awaiting review, the arm green",
                           bool(before) and not findings and names == before,
                           f"{verdict} · {told[:200] or 'no awaiting line'} · findings {findings or 'none'}"))
        repo, kit = build_repo(rows)
        if name == "purposes-listed":
            free = policy.derive_unpurposed(policy.load_namespaces(kit), policy.derive_policy_namespaces(rows))
            verdict, findings, lines = run_arm_quietly(repo, kit)
            told, names = read_awaiting(lines)
            said = f"policy purposes: {policy.UNPURPOSED_LIST} · not graded · "
            ungraded = any(ln.startswith(said) for ln in lines)
            checks.append(("no registry", f"not graded, {len(free)} derived namespace(s) awaiting review, the arm green",
                           ungraded and bool(free) and not findings and names == free,
                           f"{verdict} · {'not graded' if ungraded else 'NO not-graded line'} · {told[:200] or 'no awaiting line'}"
                           f" · findings {findings or 'none'}"))
        elif name == "purposes-shape":
            arms = [ARM[a] for a in ("arm_schema", "arm_shape", "arm_summaries", "arm_direction")]  # the [[key]] arms
            was = [run_arm_quietly(repo, kit, a)[:2] for a in arms]
            held = policy.load_namespaces(kit)
            free = policy.derive_unpurposed(held, policy.derive_policy_namespaces(rows))
            if not held or len(free) < 2:
                checks.append(("the kit copy", "a purposed namespace and two awaiting ones to plant over", False,
                               f"{len(held)} row(s), {len(free)} awaiting"))
                return print_checks(name, checks)
            plants = [("zz-none", 'purpose = "A planted purpose."\n', "names no policy namespace"),
                      (held[0]["name"], 'purpose = "A planted purpose."\n', "is written twice"),
                      (free[0], 'purpose = ""\n', "empty or absent `purpose`"),
                      (free[1], 'purpose = "A planted purpose."\nowner = "dKeptSession"\n', "unknown field `owner`")]
            write_edit(kit / policy.CATALOGUE,
                       lambda s: s + "".join(f'\n[[namespace]]\nname = "{n}"\n{body}' for n, body, _w in plants))
            found = policy.check_namespaces(policy.load_namespaces(kit),
                                            policy.derive_policy_namespaces(policy.load_catalogue(kit)))
            for n, _body, needle in plants:
                hits = [why for k, why in found if k == n]
                checks.append((f"the planted row {n}", needle, len(hits) == 1 and needle in hits[0], f"{hits or 'no finding'}"))
            checks.append(("the four planted rows", "four findings, one per row", len(found) == 4, f"{len(found)} finding(s)"))
            keys = len(policy.load_catalogue(kit))
            checks.append(("the [[key]] rows", "load_catalogue reads no [[namespace]] row as a key", keys == len(rows),
                           f"{keys} of {len(rows)} row(s)"))
            for a, (verdict, findings) in zip(arms, was):
                now = run_arm_quietly(repo, kit, a)[:2]
                checks.append(("the [[key]] arms", f"{a.name} keeps its verdict", now == (verdict, findings), f"{now[0]}"))
        elif name == "purposes-map-purpose":
            stand = "policy purposes: memory.map-purpose refuse is dTotalRecall's to arm; graded as review until it lands"
            was = run_arm_quietly(repo, kit)
            said = [ln for ln in was[2] if ln.startswith(("policy purposes: memory.map-purpose", "policy purposes: NOTE"))]
            checks.append(("the scaffold landed", "no stand-in line under the default review", not said, f"{was[0]} · {said or 'none'}"))
            write_edit(Path(repo, *POLICY_FILE), lambda s: s + '\n[memory]\nmap-purpose = "refuse"\n')
            run_fixture_git(repo, "add", POLICY_REL)
            run_fixture_git(repo, "commit", "-q", "-m", "memory.map-purpose refuse")
            run_fixture_git(repo, "update-ref", f"refs/remotes/{FIXTURE_REMOTE}/main", "HEAD")
            now = run_arm_quietly(repo, kit)
            checks.append(("refuse at the landed revision", "the stand-in line names refuse, the verdict unplanted's",
                           stand in now[2] and now[:2] == was[:2], f"{now[0]} · stand-in {'printed' if stand in now[2] else 'ABSENT'}"))
            run_fixture_git(repo, "update-ref", "-d", f"refs/remotes/{FIXTURE_REMOTE}/main")
            now = run_arm_quietly(repo, kit)
            note = next((ln for ln in now[2] if ln.startswith("policy purposes: NOTE - memory.map-purpose did not read (")), "")
            checks.append(("no landed revision", "the NOTE line, graded as review, the verdict unplanted's",
                           note.endswith("; graded as review, its catalogue default") and now[:2] == was[:2],
                           f"{now[0]} · {note[:200] or 'no NOTE line'}"))
        else:
            checks.append((name, "a purposes case", False, "no such case"))
    except subprocess.CalledProcessError as exc:
        checks.append((name, "the fixture's git", False, f"git exited {exc.returncode}: {(exc.stderr or '').strip()}"))
    finally:
        state.close()
        for root in (t, repo):
            if root is not None:
                remove_repo(root)
    return print_checks(name, checks)


def run_lists_population(name):
    """The `lists-population` case (TOOL-dWellOiledMachine-974 §7): the kit copy's `lists --check|--write
    <population> --derived <file>` over `build_legacy_repo`'s copy, run from the case repository, with
    the `unpurposed-namespaces` population seeded and pushed as its base and `<file>` the copy's own
    `lists --derive` of it. Its own derivation grades green and drains nothing; a row planted above
    the base reds `added to a shrink-only list above the base`; a derived name the list lacks reds
    `SHRINK_WHY`; the drain over the planted home removes that row alone, leaving the home as seeded;
    an unregistered population, the two-field `legacy-homes`, the append-only `landed-steps` and a
    derived row with no count each exit 2 naming what they refuse, writing nothing. It runs inside
    `read_import_state`'s hold, since the copy's ledger factory is imported here."""
    checks, t = [], Path(tempfile.mkdtemp(prefix="pol-"))
    held = read_import_state()
    pop = policy.UNPURPOSED_POPULATION
    try:
        kit = build_legacy_repo(t, LEGACY_GATE, True, also=(pop,))
        repo = t / "r"
        _ll, reg = policy.read_legacy_registration(repo, kit, pop)
        home = Path(repo, reg.home)
        seeded = home.read_bytes()

        def run_lists(flag, population, derived):
            return run_case_argv(repo, [sys.executable, str(kit / "policy.py"), "lists", flag, population,
                                        "--derived", str(derived)])
        out = subprocess.run([sys.executable, str(kit / "policy.py"), "lists", "--derive", pop], cwd=repo, check=True,
                             capture_output=True, text=True, encoding="utf-8").stdout  # its rows alone, notes on stderr
        derived, planted = t / "derived.txt", t / "planted.txt"
        derived.write_text(out, encoding="utf-8", newline="\n")
        planted.write_text(out + "zz-planted\t1\n", encoding="utf-8", newline="\n")
        rc, out = run_lists("--check", pop, derived)
        checks.append(("its own derivation", "lists --check green", rc == 0 and seeded.count(b"\n") > 1
                       and out.rstrip().endswith("policy lists: green · 0 finding(s)"), f"exit {rc} · {render_said(out, 'policy lists: ')}"))
        rc, out = run_lists("--write", pop, derived)
        checks.append(("its own derivation", "lists --write drains none, the home unchanged",
                       rc == 0 and "drained 0: none" in out and home.read_bytes() == seeded, f"exit {rc} · {render_said(out, 'drained')}"))
        sha = run_fixture_git(repo, "rev-parse", "HEAD")
        home.write_bytes(seeded + f"zz-planted\t1\t{sha}\tseeded\n".encode("utf-8"))
        rc, out = run_lists("--check", pop, planted)
        checks.append(("a row planted above the base", "lists --check names it added",
                       rc == 1 and "  zz-planted: added to a shrink-only list above the base" in out.split("\n"),
                       f"exit {rc} · {render_said(out, 'zz-planted')}"))
        rc, out = run_lists("--write", pop, derived)
        checks.append(("a row planted above the base", "lists --write drains it alone, the home as seeded",
                       rc == 0 and "drained 1: zz-planted" in out and home.read_bytes() == seeded,
                       f"exit {rc} · {render_said(out, 'drained')}"))
        rc, out = run_lists("--check", pop, planted)
        checks.append(("a derived name the list lacks", "lists --check names it with SHRINK_WHY",
                       rc == 1 and f"  zz-planted: {policy.SHRINK_WHY}" in out.split("\n"), f"exit {rc} · {render_said(out, 'zz-planted')}"))
        before = run_fixture_git(repo, "status", "--porcelain")
        for population, flag, needle in (("no-such-population", "--check", "no [[ledger]] registration names no-such-population"),
                                         (policy.LEGACY_POPULATION, "--write", f"{policy.LEGACY_POPULATION}:0 · its registration keys 2"),
                                         ("landed-steps", "--write", "landed-steps:0 · its registration's direction is append-only")):
            rc, out = run_lists(flag, population, derived)
            checks.append((f"the population {population}", f"lists {flag} refused, nothing written",
                           rc == 2 and needle in out and run_fixture_git(repo, "status", "--porcelain") == before,
                           f"exit {rc} · {render_said(out, 'refused')}"))
        malformed = t / "malformed.txt"
        malformed.write_text("zz-planted\tx\n", encoding="utf-8", newline="\n")
        rc, out = run_lists("--check", pop, malformed)
        checks.append(("a derived row with no count", "lists --check refused naming the count", rc == 2
                       and "the count is not a positive integer" in out, f"exit {rc} · {render_said(out, 'refused')}"))
    except (subprocess.CalledProcessError, RuntimeError) as exc:
        checks.append((name, "the fixture", False, f"{type(exc).__name__}: {exc}"))
    finally:
        held.close()
        remove_repo(t)
    return print_checks(name, checks)


CASES = [
    ("shape-no-empty", ARM["arm_shape"], seed_no_empty),
    ("shape-unknown-field", ARM["arm_shape"], seed_unknown_field),
    ("usage-out-of-set", ARM["arm_shape"], seed_usage_out_of_set),
    ("summary-new-key", ARM["arm_summaries"], seed_summary_new_key),
    ("usage-new-key", ARM["arm_summaries"], seed_usage_new_key),
    ("list-grew", ARM["arm_summaries"], seed_list_grew),
    ("direction-missing", ARM["arm_direction"], seed_direction_missing),
    ("direction-new-bound", ARM["arm_direction"], seed_direction_new_bound),
    ("direction-wrong-value", ARM["arm_direction"], seed_direction_wrong_value),
    (FRESH_TARGET, None, run_fresh_target),  # an outcome case: no plant and no one arm
    ("adopter-suite", None, run_adopter_suite),  # the adopter's sibling suite, which arms its refusals
    ("legacy-homes-withheld-install", None, run_legacy_withheld_install),  # no plan row and no applied file names the list (TOOL-dWitnessedBar-20)
    ("census-default-adopter", None, run_census_default_adopter),  # the census over a real install without check-line-length
    ("intake-preset", None, run_intake_preset),  # intake asks for the preset and the scaffold writes it (KICK-dKeptSession-4)
    ("govkit-source-root-refused", None, run_govkit_source_root_refused),  # run_govkit refuses the tree under test's own root
    ("arms-empty-declared", None, run_arms_empty_declared),  # every ARMS row declares its empty and why
    ("arms-empty-target", None, run_arms_empty_target),  # the announcing arms over an empty target, arm_schema over its scaffold
    ("reader-landed", None, run_reader_landed),  # outcome cases: the reader over its own repositories
    ("reader-parsed", None, run_reader_parsed),
    ("resolution-order", None, run_resolution_order),
    ("preset-every-key", None, run_preset_every_key),  # every assigned, `never` and unassigned derived key per shipped preset (KICK-dKeptSession-2, -34)
    ("preset-derived-cap", None, run_preset_derived_cap),  # a derived cap through budgets.py, empty file and strict (KICK-dKeptSession-34)
    ("on-invalid-classes", None, run_on_invalid_classes),
    ("on-invalid-strict", None, run_on_invalid_strict),
    *((c, None, run_reader_refusals) for c in READER_REFUSAL_CASES),  # the reader's refusals (TOOL-dGroundRules-21)
    ("mirror-hand-edited", ARM["arm_mirror_parity"], seed_mirror_hand_edited),
    ("mirror-absent", ARM["arm_mirror_parity"], seed_mirror_absent),
    ("mirror-direct-reader", ARM["arm_mirror_readers"], seed_mirror_direct_reader),
    ("adapter-default-stale", ARM["arm_adapter_defaults"], seed_adapter_default),  # a kit's own copy of a default (DEPL-dShippedRelease-125),
    ("adapter-default-unknown", ARM["arm_adapter_defaults"], lambda repo, kit, rows: seed_adapter_default(repo, kit, rows, "zz.unknown")),
    ("kit-copies", None, run_kit_copies),  # an outcome case: typed copies of this kit, short and whole (TOOL-dFullSatchel-2)
    ("mirror-worktree-loosened", None, run_mirror_landed),  # outcome cases: the helper over a landed L
    ("mirror-stale-last-valid", None, run_mirror_landed),
    ("mirror-stale-refuse", None, run_mirror_landed),
    ("mirror-absent-refuse", None, run_mirror_landed),
    ("mirror-commit-rewrite", None, run_mirror_landed),
    ("mirror-landed-merge", None, run_mirror_landed),
    ("mirror-stale-legacy", None, run_mirror_landed),
    ("mirror-presets-stale", None, run_mirror_landed),  # the preset store a recorded input (KICK-dKeptSession-40)
    ("mirror-pre-unit-stale", None, run_mirror_landed),  # the reader's own expected inputs (KICK-dKeptSession-49)
    ("mirror-legacy-expected", None, run_mirror_landed),  # the repository-relative inputs expected too (KICK-dKeptSession-62)
    ("mirror-linked-worktree", None, run_mirror_landed),  # the kit's place across worktrees (TOOL-aKindredCheckout-1)
    ("mirror-landed-once", None, run_mirror_landed),  # one landed lookup per process and top (TOOL-aSharedAnswer-1)
    ("mirror-shim-exit-one", None, run_mirror_landed),
    ("mirror-absent-adopter", None, run_mirror_absent_adopter),
    ("mirror-landed-parity", None, run_mirror_landed_parity),
    ("mirror-upgrade", None, run_mirror_upgrade),  # a pre-unit mirror through the adopter's check and scaffold (KICK-dKeptSession-50)
    ("mirror-input-parity", None, run_mirror_input_parity),  # the JS reader's kit inputs against policy.py's (KICK-dKeptSession-59)
    *((g, None, run_guard_case) for g in [*GUARD_PLANTS, "guard-merge-side", *GUARD_MIRROR, *GUARD_INPUTS, *GUARD_RUN,
                                          *GUARD_RENDER]),  # outcome cases: guard.py --staged
    *((g, None, run_guard_run_policy) for g in GUARD_RUN_POLICY),  # a live run's own write of the policy file
    ("legacy-homes", None, run_legacy_homes),  # an outcome case: one planted repository per case
    ("legacy-homes-main-dropped", None, run_legacy_main_dropped),  # the base is the merge-base, not the tip
    ("legacy-homes-present", None, run_legacy_present),  # gov's registry registers the list at its home, and no kit holds it
    ("settings-after-charter", None, run_settings_stage),  # the settings render's stage against the charter's
    ("reader-coverage", None, run_reader_coverage),  # an outcome case: one planted repository per case
    ("reader-coverage-relocated", None, run_reader_relocated),  # the kits at a tool root unlike gov's
    ("reader-coverage-declared", None, run_reader_declared),  # a key read only outside the scan, declared in the list
    ("reader-quoted-pattern", None, run_reader_quoted),  # a pattern key read through a quoted segment
    ("reader-coverage-carried", None, run_reader_carried),  # a build run landed with a unit carried forward
    ("reader-coverage-deferred", None, run_reader_deferred),  # a key every carrying spec of its owner defers
    ("reader-coverage-added", None, run_reader_added),  # a key the branch adds before its owner has landed
    ("reader-join", None, run_reader_join),  # an outcome case: the unnamed-keys list over the case's own design
    ("reader-join-blank", None, run_reader_join),  # arm_reader_join over a conf leaving every DESIGN_* key blank
    *((c, None, run_limit_case) for c in LIMIT_CASES),  # outcome cases: the agent limit, one repository each
    *((c, ARM["arm_schema"], s) for c, s in BUDGET_SCHEMA_SEEDS.items()),  # the size switch's schema plants
    *((c, None, run_budget_case) for c in BUDGET_CASES),  # outcome cases: the size switch
    ("budgets-ships-join", None, run_ships_join),  # the census's ships flags against the registry's exemptions
    ("budgets-home", None, run_budget_home),  # the home verb over a planted constant: home, and over one assigning nothing
    ("registry-arm", None, run_registry_arm),  # check_value's point-tag registry arm through `get` (TOOL-dWellOiledMachine-55 AC6)
    ("fixtures-guard-census", None, run_fixtures_guard_census),  # the census's enforcers inside this leg's guard
    ("census-adopter-receipt", None, run_census_adopter_receipt),  # the census graded at each row's installed path
    ("census-receiptless-target", None, run_budget_case),  # no receipt and no registry: every row announced
    ("census-ambiguous-registry", ARM["arm_cap_census"], seed_ambiguous_registry),  # two registries: one finding naming both
    ("census-window-edge", None, run_census_window_edge),  # the window's edges: depth 3 and a bare top-level file uncounted
    ("census-source-receipt", None, run_census_source_receipt),  # gov's source-mode receipt read as no receipt is
    *((CAP_CASE_PREFIX + n, None, run_cap_case) for n in CAP_CASES),  # one per census row
    *((c, None, run_pass_lane_case) for c in PASS_LANE_CASES),  # a pass-leg run and an inline red fix, end to end
    ("retries-attempts-join", None, run_retries_join),  # the retry key's maximum against the harnesses' own bound
    ("presets-complete", None, run_presets_complete),  # the named presets (KICK-dKeptSession-1): the store's plants
    ("presets-derived", None, run_presets_derived),  # the derived-default rows (KICK-dKeptSession-33): five store plants
    ("presets-pairs", None, run_presets_pairs),  # a pair broken in a preset and over a repository's override
    ("presets-repo", None, run_presets_repo),  # a repository preset admitted and refused
    ("role-models", None, run_role_models),  # a role set to a harness with no model, refused and admitted (TOOL-dWellOiledMachine-54)
    ("presets-core-only", None, run_presets_core_only),  # the load over a core-only register, and its two planted loaders
    ("preset-diff", None, run_preset_diff),  # the preset and its differing keys, three forms (KICK-dKeptSession-3)
    ("scaffold-preset", None, run_scaffold_preset),  # each shipped preset's scaffold reads its preset (KICK-dKeptSession-32)
    ("purposes-new", None, run_purposes_case),  # outcome cases: a new namespace with no purpose (KICK-dKeptSession-16),
    ("purposes-listed", None, run_purposes_case),  # a listed namespace awaiting review,
    ("purposes-drain", None, run_purposes_case),  # a purposed one drained, the row shape,
    ("purposes-shape", None, run_purposes_case),
    ("purposes-map-purpose", None, run_purposes_case),  # and memory.map-purpose's other values
    ("lists-population", None, run_lists_population),  # lists --derived over a registered population (TOOL-dWellOiledMachine-974)
]


def derive_cases(rows):
    """One `schema-empty-<name>` case per never-empty row of the shipped catalogue, then CASES."""
    return [(f"schema-empty-{r['name']}", ARM["arm_schema"], seed_empty_value(r)) for r in rows if r.get("empty") == "never"] + CASES


def run_fixture_git(repo, *args):
    """`git <args>` in a fixture repository, as the fixture's committer -> its stdout, stripped."""
    return subprocess.run(["git", "-C", str(repo), "-c", "user.name=policy-fixture", "-c", "user.email=policy-fixture@invalid",
                           "-c", "commit.gpgsign=false", *args], check=True, capture_output=True,
                          text=True, encoding="utf-8", errors="replace").stdout.strip()


def build_repo(rows):
    """A committed copy of this kit's catalogue, its summary list and its cap census at the kit's own
    path, the scaffold beside it, a consumer outside the kit that reads policy
    through the helper, and a remote-tracking ref at that commit; then the mirror rendered at it, in
    the working tree. -> (repo, kit copy)."""
    repo = Path(tempfile.mkdtemp(prefix="pol-"))
    prefix = (policy.run_git(KIT, "rev-parse", "--show-prefix") or "").strip()  # derived, never spelled
    kit = repo / prefix if prefix else repo
    kit.mkdir(parents=True, exist_ok=True)
    for name in (policy.CATALOGUE, policy.LIST, budgets.CENSUS):
        (kit / name).write_bytes((KIT / name).read_bytes().replace(b"\r\n", b"\n"))
    Path(repo, POLICY_FILE[0]).mkdir()
    Path(repo, *POLICY_FILE).write_bytes(policy.render_scaffold(rows, None).encode("utf-8"))
    Path(repo, *CONSUMER_FILE[:-1]).mkdir()
    Path(repo, *CONSUMER_FILE).write_text(CONSUMER_TEXT.replace("@helper@", json.dumps(f"../{prefix}policy-mirror.js")),
                                          encoding="utf-8", newline="\n")
    run_fixture_git(repo, "init", "-q")
    run_fixture_git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "policy fixture")
    run_fixture_git(repo, "remote", "add", FIXTURE_REMOTE, repo.as_posix())
    run_fixture_git(repo, "update-ref", f"refs/remotes/{FIXTURE_REMOTE}/main", "HEAD")
    Path(repo, *MIRROR_FILE).write_bytes(policy.render_mirror(repo, "HEAD"))
    return repo, kit


def remove_repo(repo):
    remove_tree(repo)


def read_kit_modules(stems):
    """{name: __file__} of each sys.modules entry named in `stems`, a `__file__`-less entry as None."""
    return {n: getattr(sys.modules[n], "__file__", None) for n in stems if n in sys.modules}


def check_module_state(name, before, after, lib):
    """One WRONG line per module case `name` left bound to a path that no longer exists or whose
    directory is not `lib`, where `after` differs from `before`. -> (1, 1 if any else 0)."""
    norm = lambda p: os.path.normcase(os.path.abspath(p))  # noqa: E731  (a case-folded drive is no difference)
    left = 0
    for module, path in sorted(after.items()):
        if path is None or (before.get(module) is not None and norm(before[module]) == norm(path)):
            continue
        shown = Path(path).as_posix()
        if not os.path.exists(path):
            print(f"policy-fixture: module-state · WRONG: {name} left {module} at {shown}, which no longer exists")
        elif norm(os.path.dirname(path)) != norm(lib):
            print(f"policy-fixture: module-state · WRONG: {name} left {module} at {shown}, outside {Path(lib).as_posix()}")
        else:
            continue
        left = 1
    return 1, left


def run_fixture(only=None):
    """Every case of `derive_cases`, or the one named `only`, then the guard-trace and guard-line
    checks; -> 1 on any WRONG or no assertion. The module-state arm (TOOL-aDeferredReader-2 S2) takes
    `read_kit_modules` of the real memory-tree kit's module stems before and after each case, outcome
    and seeded alike, and `check_module_state` blames the case for any it left bound to a path absent
    from disk or outside that kit; one `module-state` summary line follows the loop. It reads
    `__file__` and the disk, never the objects `read_import_state` holds, and does not check
    `sys.path`, another kit's modules, a leak the case undoes itself, a rebind between two real-kit
    objects, a child process's imports, or an entry that is None or has no `__file__`."""
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GOV_REMOTE", "GOV_DEFAULT_BRANCH"):
        os.environ.pop(var, None)  # the fixture's own repository and remote, whatever the caller exported
    if sys.pycache_prefix is not None:  # TOOL-dGroundRules-52 S15: a prefixed cache read has no `__pycache__` parent to map
        print("policy-fixture: guard-trace · WRONG sys.pycache_prefix is set")
        return 1
    rows = policy.load_catalogue(KIT)
    cases = [c for c in derive_cases(rows) if only in (None, c[0])]
    if not cases:
        print(f"policy-fixture: no case named {only}", file=sys.stderr)
        return 2
    top = derive_source_top()
    if top.parts:  # outside a repository nothing is traced, and the empty trace is check_guard_trace's WRONG
        try:
            git_dirs = read_source_git_dirs(top)
        except RuntimeError as exc:
            print(f"policy-fixture: guard-trace · WRONG: {exc}, so no case ran")
            return 1
        top, tmp = os.path.realpath(top), os.path.realpath(tempfile.gettempdir())
        # a case's directory sits under tempfile's root, so that root holding the source shelters no case
        TRACE_ROOTS[:] = [top, None if os.path.normcase(top).startswith(os.path.normcase(tmp) + os.sep) else tmp, git_dirs]
        sys.addaudithook(add_source_read)
    asserted, wrong = 0, 0
    try:
        lib = resolve_kit_dir("memory-tree", "tree_lib.py", KIT)
        stems = {p.stem for p in Path(lib).glob("*.py")}
    except LookupError as exc:
        print(f"policy-fixture: module-state · WRONG: {exc}, so no case was fingerprinted")
        lib, asserted, wrong = None, 1, 1
    printed, left = 0, 0
    for name, arm, seed in cases:
        before = read_kit_modules(stems) if lib else {}
        if arm is None:  # an outcome case runs itself
            a, w = seed(name)
            asserted += a
            wrong += w
        else:
            repo, kit = build_repo(rows)
            try:
                files = [kit / policy.CATALOGUE, kit / policy.LIST, kit / budgets.CENSUS,
                         Path(repo, *POLICY_FILE), Path(repo, *MIRROR_FILE), Path(repo, *CONSUMER_FILE)]
                saved = {p: p.read_bytes() for p in files}
                held = set(repo.rglob("*"))
                key, needle = seed(repo, kit, rows)
                _pop, findings = run_arm(arm, repo, kit)
                hit = any(k == key and needle in why for k, why in findings)
                asserted += 1
                wrong += not hit
                print(f"policy-fixture: {name} · " + ("RED as planted" if hit else
                      f"WRONG: no finding names {key} with '{needle}'; it found {findings or 'nothing'}"))
                if name == "summary-new-key":
                    # The list never gains a name: `lists --write` over the planted copy leaves it out,
                    # and `lists --check` stays red.
                    policy.write_list(kit)
                    kept = PLANTED in policy.parse_list((kit / policy.LIST).read_text(encoding="utf-8"))
                    still = any(k == PLANTED for k, _w in policy.check_list(kit, policy.resolve_compare_base(kit))[0])
                    asserted += 2
                    wrong += kept + (not still)
                    print(f"policy-fixture: {name} · lists --write " + ("WRONG: it added the planted row" if kept else
                          "left the planted row out") + " · lists --check " + ("still red" if still else "WRONG: green"))
                for p, b in saved.items():
                    p.write_bytes(b)
                for p in set(repo.rglob("*")) - held:  # a file the seed added is no part of the unplanted copy
                    if p.is_file() and ".git" not in p.relative_to(repo).parts:
                        p.unlink()
                _pop, findings = run_arm(arm, repo, kit)
                asserted += 1
                wrong += bool(findings)
                print(f"policy-fixture: {name} · " + (f"WRONG: unplanted reds {findings}" if findings else "green unplanted"))
            finally:
                remove_repo(repo)
        if lib:
            a, w = check_module_state(name, before, read_kit_modules(stems), lib)
            asserted += a
            wrong += w
            printed += 1
            left += w
    if lib:
        print(f"policy-fixture: module-state · {printed} case(s) fingerprinted, {left} left a kit module "
              f"outside {Path(lib).as_posix()}")
    for check in (check_guard_trace, check_guard_lines):
        a, w = check()
        asserted += a
        wrong += w
    print(f"policy-fixture: {asserted} assertion(s) executed · {wrong} wrong")
    return 1 if wrong or not asserted else 0


# THE OWNER'S OPT-IN (TOOL-aWarnedSuite-2), INLINED byte-identically from the canonical copy named
# on its marker line and gated by the resolve-python self-test. Under an agent this suite starts
# only on the owner's typed grant, and an admitted run clears CLAUDECODE so what it nests runs too.
# >>> suite_grant_py — canonical copy: suite_grant.py in gov's lib dir (byte-identical; gated)
def check_suite_grant(name, covers):
    """Return when this launch may run the suite <name>; else print the refusal and exit 77."""
    import os
    import re
    import sys
    import time
    if not os.environ.get("CLAUDECODE"):
        return
    life = 43200
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sid):
        sid = ""
    now = int(time.time())
    common = ""
    if sid:
        # walk up from the suite's own directory to the nearest .git; a FILE means a linked
        # worktree: its gitdir line, then the commondir file beside it, relative to the file's dir
        d = os.path.abspath(os.path.dirname(sys.argv[0]) or ".")
        while True:
            dot = os.path.join(d, ".git")
            if os.path.isdir(dot):
                common = dot
                break
            if os.path.isfile(dot):
                try:
                    with open(dot, encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                if not line.startswith("gitdir: ") or len(line) == len("gitdir: "):
                    break
                g = line[len("gitdir: "):]
                if not re.match(r"/|[A-Za-z]:", g):
                    g = os.path.join(d, g)
                try:
                    with open(os.path.join(g, "commondir"), encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                common = g if not line else line if re.match(r"/|[A-Za-z]:", line) else os.path.join(g, line)
                break
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    if common:
        try:
            with open(os.path.join(common, "suite-grants", sid + ".tsv"), encoding="utf-8",
                      errors="replace", newline="") as fh:
                for raw in fh:
                    at, s, names = (re.split(r"\t+", raw.rstrip("\n").strip("\t"), maxsplit=2) + ["", ""])[:3]
                    names = names.rstrip("\r")
                    if not at.isdigit() or not at.isascii():
                        continue
                    if s == sid and 0 <= now - int(at) <= life:
                        if (" %s " % name) in (" %s " % names) or " all " in (" %s " % names):
                            return
        except OSError:
            pass
    sys.stdout.flush()
    sys.stdout.buffer.write(("skipped — %s · owner opt-in absent\n  %s covers %s. To let an agent run it "
                             "in this session, the owner types this line in chat: slow suites: %s\n"
                             % (name, name, covers, name)).encode("utf-8"))
    sys.stdout.buffer.flush()
    sys.exit(77)
# <<< suite_grant_py


USAGE = "usage: python check_policy.py [--repo <dir>] | --fixture [--strict-from <dir>] [<case>] | --live"


def main(argv):
    global STRICT_FROM
    if argv == ["--live"]:
        return run_live()
    if argv[:1] == ["--fixture"]:
        init_owned_tempdir()
        rest = argv[1:]
        if rest[:1] == ["--strict-from"] and len(rest) >= 2:
            STRICT_FROM, rest = rest[1], rest[2:]
        if len(rest) <= 1 and rest[:1] != ["--strict-from"]:
            if not rest:
                check_suite_grant(os.path.basename(sys.argv[0]), "the policy fixtures leg")
                os.environ.pop("CLAUDECODE", None)
            return run_fixture(*rest)
        print(USAGE, file=sys.stderr)
        return 2
    if argv and not (len(argv) == 2 and argv[0] == "--repo"):
        print(USAGE, file=sys.stderr)
        return 2
    repo = argv[1] if argv else (policy.run_git(Path.cwd(), "rev-parse", "--show-toplevel") or "").strip()
    if not repo or not Path(repo).is_dir():
        print(f"policy-check: no repository to grade ({repo or 'the working directory is in none'})", file=sys.stderr)
        return 2
    red = 0
    for arm in ARMS:
        verdict, findings = run_arm(arm, repo, KIT)
        print(f"policy-check: {arm.name} · {verdict}")
        for key, why in findings:
            print(f"  {key}: {why}")
        red += len(findings)
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
