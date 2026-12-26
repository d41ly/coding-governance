#!/usr/bin/env python3
"""check_roles.py — the role files, the workflow table and the governing doc agree (TOOL-aOrientedCast-1).

    python check_roles.py [--root <dir>] [--write]
    python check_roles.py [--root <dir>] --legacy-rows --out <path>
    python check_roles.py --print-tag-rows role|stage < <a role file or workflows.toml>
    python check_roles.py --print-rows role|workflow < <a role file or workflows.toml>
    python check_roles.py [--root <dir>] --check-actor-patch <file>
    python check_roles.py [--root <dir>] --scenario-rows <file>

THE COMPOSITION (TOOL-dBoundRoles-20). Every rule from R2 on grades the role and workflow kinds as
`roles_lib.build_roles` and `build_workflows` compose them: gov's role files and table with the
overlay's `[[role]]` and `[[workflow]]` rows at HEAD, through the playbook kit's `compose` verb, so a
repository's own role or entry, tagged `role.adopter.<name>` or `workflow.adopter.<name>`, is graded by
the rules gov's are and no closed population of slots or names sits in this file. A repository row
carries no body: R5's body and static-block arms pass it over with one note, its `budget` still read. A
refused composition is a defect per line; an unarmed one a note, gov's rows graded alone. The README's
catalogue region renders gov's own rows. `--check-actor-patch <file>` reads `{"item", "original"}`, the
composed item row whose actor an `amends` patched to a repository role and gov's original actor, and prints
each refusal of `roles_lib.check_actor_patch`, exit 1, or exits 0; the loop kit's item check runs it by
subprocess. `--scenario-rows <file>` reads `{kind tag: [row]}`, a build's activated scenario rows, grades
the composition they join and prints each composed tag with its `origin`.

The kit directory is this script's own directory and the tool root its parent; `--root` defaults to
the git toplevel of the working directory. One line per defect, `roles: <path>: <rule> — <what>`,
then one summary line naming every count it graded and each role unit's bytes by its tag. Exit 0 clean, 1 on any
defect, 2 when the check is unarmed. `--write` renders the README's catalogue region and writes it,
touching nothing else, then grades as usual. `--print-tag-rows` prints the tag index's rows of the
text on stdin and grades nothing (TOOL-dBoundRoles-14), as `print_tag_rows` says; `--print-rows`
prints the same text's rows for the playbook kit's overlay composition and grades nothing, as
`print_rows` says (TOOL-dBoundRoles-81). `--legacy-rows --out <path>` writes every path R16 would refuse, one per line under a `#` header naming HEAD's commit, and
grades nothing: the seed the memory-tree kit's `legacy_ledger.py seed --home` runs, once, as
`write_legacy_rows` says (TOOL-dBoundRoles-17 S6).

  R0  no `.memory-tree.conf`, no CHARTER key in it, or no file at that path; a blank or absent
      MEMORY_ROOT in it (TOOL-aOrientedCast-19); a governing doc that
      carries no practice rule tag, between its practices markers or under a numbered first heading,
      and no `## §<n> — ` heading, a tagged doc lacking a carried section, each
      `roles_lib.CARRIED_SECTIONS` names (`## Facts`), or a practice tag repeated (exit 2)
  R1  zero role files or zero workflow entries, or a tagged charter no role's `rules` cites a tag
      of: a check that graded nothing is DEAD PROBE
  R2  a front-matter defect: unknown, indented, repeated or missing key, the keys and which are
      required read from `role-schema.toml` through `roles_lib.load_role_schema`, an absent or
      invalid schema exit 2 (`rules` may be empty; `mandatory`, `output`, `never` and `return` may
      not, on any role); `name` not the file stem; `writes` outside its set; `agent` not
      true/false; `tools`, `model` or `effort` absent on an agent role, or an `effort` outside the
      five levels or below the floor `medium` (TOOL-dBoundRoles-23 S5); a role file whose slot is `default`, reserved for the blanket key
      `roles.effort.default` (TOOL-dBoundRoles-21 S3, S4); a `gates` field on an `agent: false`
      role or naming a leg as R12 grades a `[gates]` row; a `return` template
      `parse_return_template` refuses, a required `outcome` of a closed set among what it owes
      (TOOL-dBoundRoles-2), or whose `outcome` set holds an arm's value, `refused` or `probe`, which
      `role-schema.toml`'s `[return.<arm>]` table declares once for every role (TOOL-dBoundRoles-26 S1,
      TOOL-dFurnishedOrders-15 S1); a `layer` that is no `layer.<seg>` tag or names no `[[layer]]` row of the
      playbook kit's `layers.toml`, joined only where that register resolves and a `roles: note:`
      otherwise; an `acts-as` other than `item` or `cycle`. The summary counts the roles per layer
      and per `acts-as` value (TOOL-dBoundRoles-1). A `shapes` value that is no list of distinct
      kinds of `roles_lib.WORKFLOW_KINDS` (TOOL-dBoundRoles-16 S5). A `verifies` value that is neither
      `none` alone nor a list of distinct classes of `roles_lib.VERIFY_CLASSES`, whether the class a verifier
      names is the one its work order hands it ungraded (TOOL-dFurnishedOrders-5 S1). THE FIELD JOIN (TOOL-dBoundRoles-20
      S2): a `[[field]]` row of `role-row-schema.toml` naming no key here, a key no row names, or a row
      shaped other than its key, a `list`, `entries` or `class` key a `set`; a repository row whose
      `name` is not its tag's name; and the role composition's refusals, `check_core_fields`' among them
  R3  a `reads` key outside the vocabulary, named twice, or `card:reuse` or `upstream:rows` without `?`,
      each entry read through `parse_read_key`, so `task:title` and its tag `field.task.title` are one key;
      a `subject-reads` entry that is no `input:` key, that the role's `reads` does not list or that is named
      twice, a verifier declaring none, and one on a role that verifies nothing (TOOL-dFurnishedOrders-22 S2),
      each member of a group `a|b` held to the same, and a group of fewer than two (TOOL-dFurnishedOrders-32 S1),
      whether a slot is the role's subject or only its criterion ungraded;
      and THE SLICE JOIN (TOOL-dFurnishedOrders-8 S6): a `slices` entry that is no `doc.<name>#<seg>` tag,
      that the playbook kit's `gov_tag.py show` does not resolve to one `##` section, or that the role names
      twice, one line each naming the role file and the entry, as `roles_lib.check_slices` reads them. With no
      tag resolver installed one `roles: note:` says so and no slice is resolved, and a slice of a document the
      registry places at a path this tree does not hold is one `roles: note:` too
  R4  a `rules` entry that is not a lowercase tag optionally ending in `?`, a tag named twice, or a
      bare tag naming no practice of a tagged charter; an optional (`?`) tag its practices lack
      prints one `roles: note:`. A pre-tag (v3.x) charter resolves no tag and prints one note
  R5  a body empty, carrying a `# `/`## ` line or a token other than
      {{MEMORY_ROOT}} and {{KIT_DIR}}, or spelling the file name of a protocol the charter's Protocols section
      names, `parse_charter`'s `protocol_files`, none where it holds no such section; a body line carrying `never`, `do not`, `don't` or `must not`, matched ignoring case as
      whole words, one line each naming its line, since a limit lives in `never` and the body
      states the job (TOOL-dBoundRoles-2 S3); and THE BUDGET (TOOL-dBoundRoles-15 S3): every role's
      whole static block, `roles_lib.render_static_block`'s bytes, CR stripped, `## Charter`
      included, rendered with the gate legs the house policy grants it, the document registry where
      the playbook kit's reads and no `Missing required unit:` line, over the role's `budget`
      front-matter key, read by `roles_lib.read_role_budget`, whether `agent` is true or false; a role
      with no `budget`, or one that is no decimal integer, names the slot. The budget half obeys
      the policy kit's size switch for the family cap `role-body` (TOOL-dGroundRules-9): under `warn` it prints a `BUDGET WARN` line and
      is no defect, unless the repository owns the role's source and grew it since the compare base, its
      front matter's `budget` key left out, which is a defect naming both byte counts and the base
      (TOOL-dFreeFlow-14 S5). The install receipt `.governance/install.json` decides ownership: its `mode` is
      `source`, or the source's row has the role `adopter-owned` or the evidence `unattributed`, or the source's
      bytes differ from the ones its row records, so an install or update of the kit is never a growth defect. A source not owned, or a base that does not answer, is named on the warn line
      as growth not graded (TOOL-dGradedGrowth-1); with no policy kit, or a refusing reader, it is a defect as
      before
  R6  a workflow entry with an unknown, missing or repeated key or name, an unknown `driver`, or a
      `trigger` carrying a newline; a gov workflow no `[[workflow]]` row of the loop definition places,
      a loop row naming no workflow here that `instructions.exclude` did not take out, the one walk a
      missing gov entry reds by, or a loop definition that does not read, one line
      (TOOL-dDeclaredLoop-1); a repository entry whose `name` is not its tag's, the workflow
      composition's refusals, and `workflow-schema.toml`'s field join to the entry keys
      (TOOL-dBoundRoles-20 S2, S4): a workflow's order and step are the loop
      definition's, so a `stage` or `step` key here is an unknown key. An entry may omit
      `stages`, `merge`, `twin`, `of` and `experiment`, and one listing no role `kind`, `checklist`
      and `orientation` too (TOOL-dBoundRoles-16 S2)
  R7  a role whose `workflow` names no entry, or whose entry does not list it
  R8  a `roles` entry naming no role file; an agent or workflow driver with no role; a role file no
      entry lists; and THE MATRIX ARM (TOOL-dBoundRoles-20 S7): a composed role acting as `item`, gov's
      or the repository's, that no composed entry lists and no composed item names as its actor, the
      items composed only where an entry does not list it; and a member of a `roles_lib.ROLE_SETS` row no role
      file holds, which every render leaves out of the set with one note, unless `instructions.exclude`
      names it as `role.<slot>` (TOOL-dFurnishedOrders-29 S25)
  R9  a workflow driver whose harness is not a `{prefix}/<home>/<file>.js` path, or that declares no
      `[[workflow.stages]]` row; stage rows on another driver, or a `stages` that is no array of
      tables; and per row (TOOL-dBoundRoles-22 S4), a `key` outside its pattern or repeated in its
      entry, a `role` outside the entry's roles or naming an `agent: false` role, a `fan` or `cap`
      that is not an integer of at least 1, an `effort` outside the five levels, a `receives` or
      `returns` that is no list or holds an entry outside the loop kit's row kinds, and a `cap` above
      `runtime.agents-in-flight` (TOOL-dBoundRoles-22 S5), each one line naming the entry and the
      stage. The row kinds are what the loop kit's `upstream.py kinds` prints; where it does not
      answer, each entry is graded by the `seg` shape alone and one `roles: note:` says so. With no
      policy kit the cap arm prints one `roles: note:` calling it unarmed and grades no cap. A
      well-formed harness the tree does not hold prints one `roles: note:`. THE SHAPES
      (TOOL-dBoundRoles-16): a `[[kind]]` row naming no kind of the five, a kind no row names, a
      row's unknown key, a `fan` or `cap` that is not an integer of at least 1 (on the `experiment`
      row, present at all), a `merge` outside its four values, a `twin` neither `never` nor a dotted
      policy key, and a `cap` above the agent limit; an entry's or a row's `kind` naming no row; a
      `checklist` or `orientation` neither `none` nor a `unit.<seg>` tag, or a tag the playbook
      kit's `read_units` holds no unit of, a `roles: note:` calling the join unarmed where that kit
      does not resolve; an entry's `merge` or `twin` as the row's; a `twin` entry whose `of` names
      no other entry, and `of` on any other; a `[workflow.experiment]` table on a non-experiment
      entry, or an experiment entry's table missing or breaking one of its rules, as
      `check_experiment_table` lists them; and one line per role and kind naming every stage whose
      kind, its row's else its entry's, the role's `shapes` does not declare. A row's `fan` and
      `cap` are graded after its kind's defaults, and a cap above the limit at the row only where
      the row sets it, since its kind's row is graded once. The summary counts the entries per kind
      and the unit tags resolved
  R10 a level-5 unit of the overlay at HEAD selecting a `role.` tag, read by `roles_lib.read_role_units`,
      that selects a role no role file defines, or whose text carries a `# `/`## ` line, a token other
      than {{MEMORY_ROOT}}, or the file name of a protocol the charter's Protocols section names, R5's
      list, each named by its unit tag; and the read refused, or no playbook kit to read it (TOOL-dBoundRoles-19
      S4). A house text file `house/<role>.md` the kit still holds is read by no render: one
      `roles: note:` per file names the upgrade step that moves it into the overlay
  R11 the README's catalogue region absent, or different from a fresh render
  R12 a `house/policy.toml` defect, one line per line of `roles_lib.load_policy`'s refusal: the file
      unreadable or not TOML, an absent file being an empty fallback that no defect names, since each
      level then falls to the policy keys and the role's declared `effort` (TOOL-dBoundRoles-21 S7);
      an unknown key, no `default`, a level outside the five or below the floor `medium`
      (TOOL-dBoundRoles-23 S5), a role entry
      naming no role file or an `agent: false` role, a stages table naming no workflow or a
      workflow with no stage rows, or a stage key that workflow's rows do not hold; under
      `effort.profiles`, a profile that is not a table, any of those defects in its own `default`,
      `roles` and `stages`, or a `match` that is absent, not a list of strings, empty, holding an
      entry that is not one word, or holding a word an earlier profile holds
      (TOOL-aProfiledEffort-1); under `[gates]`, a key
      naming no role file or an `agent: false` role, a value that is not a list of strings, or a
      leg name the tool root's gate manifest does not hold, checked only when that manifest reads
      and a `roles: note:` otherwise (TOOL-aOrientedCast-11); a name ending in `?` is optional, so
      a leg the manifest lacks is a `roles: note:` too, and a `?` alone names no leg
      (TOOL-aOrientedCast-13). A row there applies only to a role whose file carries no `gates`
      field, and both homes are graded by `roles_lib.check_gate_names` (TOOL-dBoundRoles-21 S6)
  R13 a `mandatory` value carrying a token other than {{MEMORY_ROOT}}; or one calling its role
      mandatory (anything but `no` or `no — <when>`) whose `workflow` entry's `enforced-by` holds no
      hook entry, one whose first word is a `.js` file name, and that carries no
      `unenforced — <why>` clause (TOOL-aOrientedCast-17); and each `never` entry
      `roles_lib.check_never_entries` refuses: no ` — `, an enforcer that is neither a script a kit
      holds (its first word a `.js`, `.py` or `.sh` file in the tool root or one directory under
      it), a `leg: <name>` of the tool root's gate manifest (a note where it does not read), nor
      `unenforced — <why>` with a reason (TOOL-dBoundRoles-2 S2). The summary counts the entries
      graded and the `unenforced` ones
  R14 an `output` value carrying a token other than {{MEMORY_ROOT}}; or a `spec`, `review`,
      `product` or `records` writer's `output` lacking its class's folder spelling from
      WRITE_FOLDERS (TOOL-aOrientedCast-17)
  R15 a row of `<MEMORY_ROOT>/project/role-stand-in-waiver.txt` with a bad date, attribution, role,
      build or reason, or repeating a held `(build, role)`; a `*-stand-in.md` handoff under a
      build's `prompts/` with no marker, or whose `(build, role)` no row covers; a row covering no
      such declaration (stale). Every valid row prints one `roles: note: stand-in waiver` line
      (TOOL-aOrientedCast-19)
  R16 a work order, a file under a build's `prompts/` named as `handoff.py render` names one for a
      catalogue role, whose `gov:handoff` marker is absent or carries no `item=`; a return, a
      `research` record under a build's `build/` whose text, its `**Answers:**` lines set aside, names
      exactly one work order's file name, carrying no `**Answers:** <path> task-sha=<12hex>` line, or
      one naming another path, or whose `task-sha` is not that work order's marker's, as
      `roles_lib.scan_work_orders` reads them (TOOL-dBoundRoles-17 S5). A path
      `<MEMORY_ROOT>/project/work-order-legacy.txt` lists, an exact path, is skipped; a row naming a
      path that no longer offends is counted stale in the summary and never red. With no home, or a
      failed seed's unarmed one, one `roles: note: R16 unarmed` line names the seed command and
      nothing is graded
  R17 a policy key gov's own text of a role cites, its body and closing sections, the key in backticks
      as `roles_lib.scan_cited_keys`, the handoff render's test, finds it and a key of the policy kit's
      catalogue, that a route spawning the role does not hand: one defect per
      citation `roles_lib.HANDED_POLICY_KEYS`, read at call time, does not hold, the `handoff.py
      render` route; one per held workflow harness whose stage row maps to the citing role and whose
      text never spells the key; and one per member of that tuple naming no catalogue key, else
      cited by no role file gov ships, an excluded role's included (TOOL-dFreeFlow-13 S3). A key an
      overlay unit's text cites is never a defect: where a route spawning the role does not hand it, it
      is one `roles: note:` line per unit and key naming the unit's tag and each such route, and it
      counts nowhere else (TOOL-dGradedGrowth-2 S4). With no catalogue read, one `roles: note: R17
      unarmed` line and nothing is graded; the summary counts gov's citations and the routes graded
  R18 the sub-heads under `## The brief` that the kickoff checker's `--brief-skeleton` prints, joined
      ignoring case with `roles_lib.READ_FAMILIES["brief"]`, `prompt` with the `## The prompt` section:
      a sub-head that is no key and that `roles_lib.UNHANDED_BRIEF_HEADS` does not declare; a key with
      no sub-head; a key no role file gov ships names in its `reads`, an excluded role's included; and a
      declaration whose reason is blank, whose sub-head the skeleton does not write, or that names a key
      the family holds. A `### Prompt` sub-head is refused whatever is declared, and a declaration of it
      is a defect, since `prompt` is read from `## The prompt`. A checker that exits non-zero, does not answer in its bound or prints no
      sub-head is one defect and grades nothing more. With no kickoff checker or no bash, one `roles:
      note: R18 unarmed` line and nothing is graded; the summary counts the sub-heads, the keys and the
      declarations (TOOL-dTwinnedHeads-1)
  R19 a role file the kit ships whose `writes` is `product` and whose body does not name the closing command,
      `{{KIT_DIR}}/close_pass.py`, or that names it where no such file sits beside this checker.
      The summary counts the roles graded, and with none one `roles: note: R19 unarmed` line says so
      (TOOL-aStraightErrand-1)

WHAT THIS DOES NOT CHECK, because a structural check reads as a semantic one to everybody who did not
write it: the MEANING of a body; the truth of an `enforced-by` entry; a `tools:` name, which moves
with the CLI; a command harness, which is graded for presence only; and whether the kit of a harness
the tree does not hold should be installed, which is a `note` here and the wiring check's to report;
whether a cited rule suits its role; and whether a bare tag exists in every v4.x seed an adopter may
hold. A role unit's size is printed and never graded here: the unit grammar holds it to its budget. R13 reads a
first word ending in `.js` as a hook by spelling convention alone, never asking whether that script
exists, is wired or refuses an inline stand-in. A `never` entry's script is graded for presence
alone and its leg for a name in the manifest: whether that enforcer refuses what the entry names is a
review question. R5's body arm sees only its four words, so a limit phrased otherwise ("you are not
designing in this pass") passes; R14 does not compare an `output` with where the role
actually writes; and a `mandatory` value's when-clause is never tested for truth. R15 does not check
whether the tool truly could not spawn, whether the `owner` who signed a row is the owner, whether a
reason says anything, whether a marker's build matches its folder, an inline stand-in nobody
declared, or a declared stand-in that was in fact spawned, which is harmless overstatement. R9 does
not compare a stage row's `fan` or `cap` with the harness literal it states, nor `cap` with `fan`,
nor whether a stage truly takes and hands on the row kinds it names, nor a key a row adds beside its
seven fields and its `kind`. Nor does it check what a merge or a twin does, which the harnesses own;
that a listed role of a stage-less entry declares the entry's kind; the value a `twin` key holds; a
unit's status, so a retired tag still joins; or that an experiment's `cases` file is a case set.
R16 does not see a work order written under another name, a return recorded under another kind,
naming its work order by no file name or naming two, nor whether an `item=` tag names an item the
loop defines; the renderer checks the tag's shape alone.
R17 grades the tuple, not that `render_handoff` honours it, which the roles suite's arm observes; a
harness's spelling of the key, not that it reads the key, hands its value or hands it on the right
branch; that a role obeys a value it is handed; and it does not see a citation outside backticks, a key the
overlay declares outside gov's catalogue, a citation in a repository's own role row, which carries no body, or
a route that is neither `handoff.py render` nor a stage row's harness, such as the build
Skill's steps.
R18 joins only sub-heads and `## The prompt`, so it does not see a new `## ` section of the skeleton; nor a
second sub-head of one name, which `extract_brief_section` never reads; nor whether a declared reason is
true; nor whether the right roles read a key, only that one does; nor a filled brief, which the unattended
kit's own check grades; nor anything at all where it printed its unarmed note.
R19 sees the command's path in the body, not that the text around it tells the role to run it.
"""
import functools
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import tomllib

KIT_DIR = pathlib.Path(__file__).absolute().parent
sys.path.insert(0, str(KIT_DIR))
try:
    import roles_lib as lib  # noqa: E402  (the kit's own library, beside this file)
except Exception as _e:  # the library derives its key set from role-schema.toml at import: exit 2 naming it
    if type(_e).__name__ != "RolesError":
        raise
    print("roles: %s" % _e)
    sys.exit(2)

WORKFLOW_KEYS =("name", "driver", "harness", "roles", "stages", "enforced-by", "trigger",
                 "kind", "checklist", "orientation", "merge", "twin", "of", "experiment")
#: The entry keys read as sets in the workflow kind's row schema, `workflow-schema.toml`, every other a scalar;
#: R6 joins that file's `[[field]]` rows to WORKFLOW_KEYS by these shapes (TOOL-dBoundRoles-20 S2).
WORKFLOW_SET_KEYS = ("roles", "enforced-by")
#: The keys a repository or scenario entry carries beside its own, which the composition derives (S3).
COMPOSED_KEYS = ("origin", "tag")
#: The entry keys R6 lets every entry omit: its stage rows, the two its kind defaults, and the two only a
#: `twin` or an `experiment` entry carries (TOOL-dBoundRoles-16 S2).
OPTIONAL_WORKFLOW_KEYS = ("stages", "merge", "twin", "of", "experiment")
#: The shape keys an entry listing no role may omit, as `bookkeeping` carries none (TOOL-dBoundRoles-16 S2).
SHAPE_KEYS = ("kind", "checklist", "orientation")
#: A `[[kind]]` row's keys, an entry's `merge` values and its `[workflow.experiment]` table's keys (S1, S4).
KIND_ROW_KEYS = ("kind", "fan", "cap", "merge", "twin")
MERGES = ("none", "concat", "synth", "defect-map")
EXPERIMENT_KEYS = ("cases", "variants", "fan", "scorer", "judge", "reruns")
#: A `checklist` or `orientation` tag's shape, the `unit` namespace's; R9 then joins it to a declared unit.
UNIT_TAG_RE = re.compile(r"^unit(\.[a-z0-9][a-z0-9-]*)+$")
#: A `twin` value other than `never`: a dotted policy key, whose value this kit never reads (S2).
POLICY_KEY_RE = re.compile(r"^[a-z][a-z0-9-]*(\.[a-z][a-z0-9-]*)+$")
DRIVERS = ("agent", "workflow", "program", "main-loop")
WRITES = ("none", "spec", "product", "review", "records")
#: The kit's program that closes a product writer's pass, R19's subject.
CLOSING_COMMAND = "close_pass.py"
#: The keys every role carries and those only an agent role must, and the required keys that may be
#: empty: derived from the role schema's rows, never typed (TOOL-dBoundRoles-2 S1).
_SCHEMA = lib.load_role_schema()
#: The two `acts-as` values (TOOL-dBoundRoles-1 S1): a role acting in an item, or one serving the cycle,
#: read from the `choice` row's `values` (TOOL-dBoundRoles-43 S8), never typed here.
ACTS_AS = next(r["values"] for r in _SCHEMA if r["key"] == "acts-as")
#: A `layer` value's shape, the playbook register's tag grammar, its word the `tag` row's `ns`; R2 joins
#: it to a row of that register.
LAYER_TAG_RE = re.compile(r"^%s(\.[a-z][a-z0-9-]*)+$" % next(r["ns"] for r in _SCHEMA if r["key"] == "layer"))
REQUIRED_ROLE_KEYS = tuple(r["key"] for r in _SCHEMA if r["required"] == "every")
AGENT_ROLE_KEYS = tuple(r["key"] for r in _SCHEMA if r["required"] == "agent")
EMPTY_ROLE_KEYS = frozenset(r["key"] for r in _SCHEMA if r["empty"])
#: A `mandatory` value calling its role optional: exactly `no`, or `no — <when it is used>` (R13).
NOT_MANDATORY_RE = re.compile(r"^no(?: — .+)?$")
#: A mandatory value's own statement that no hook enforces it (R13).
UNENFORCED_RE = re.compile(r"\bunenforced — \S")
#: An `enforced-by` entry naming a hook: its first word is a `.js` script's file name (R13).
HOOK_ENTRY_RE = re.compile(r"^[^\s/\\]+\.js(?=[\s,]|$)")
STAGE_KEY_RE = re.compile(r"^[a-z][A-Za-z]*$")
#: A row kind's shape where the loop kit does not print its closed set: one tag segment, the loop kit's
#: `loop_lib.py#SEG` spelled again, since a kit imports no sibling kit (TOOL-dBoundRoles-22 §4).
ROW_KIND_SEG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
JS_HARNESS_RE = re.compile(r"^\{prefix\}/[^/{}\s]+/[^/{}\s]+\.js$")
REGION_OPEN, REGION_CLOSE = "<!-- gen:roles-catalogue -->", "<!-- /gen:roles-catalogue -->"


def resolve_display_path(root, p):
    """`p` relative to the root, forward-slashed; absolute when it lies outside it."""
    p, root = pathlib.Path(p).absolute(), pathlib.Path(root).absolute()
    return p.relative_to(root).as_posix() if root in p.parents else p.as_posix()


#: The `budget` key line of a role's front matter, the space `lib.parse_front_matter` strips before its colon
#: admitted; `measure_source_bytes` looks for it in the front matter alone.
BUDGET_KEY_RE = re.compile(r"^budget[ \t]*:[^\n]*\n?", re.M)
#: The install receipt at the repository's root, the one record of which bytes the deployer wrote.
RECEIPT_REL = ".governance/install.json"


def measure_source_bytes(data):
    """The bytes of a role source, `data`, with carriage returns and its front matter's `budget` key left out, so
    raising a budget is never read as growth (TOOL-dFreeFlow-14 S5) and a body line opening `budget:` counts
    (TOOL-dGradedGrowth-1 S3)."""
    text = data.decode("utf-8", "replace").replace("\r", "")
    m = lib.FRONT_MATTER_RE.match(text)
    cut = m.end() if m else 0
    return len((BUDGET_KEY_RE.sub("", text[:cut], count=1) + text[cut:]).encode("utf-8"))


def check_source_owned(top, rel, data):
    """The empty string where the repository at `top` owns the role source `rel`, whose working bytes are `data`,
    else the reason its growth is not graded (TOOL-dGradedGrowth-1 S1). Gov's own receipt reads
    `"mode": "source"` and owns every source. An adopter owns one whose receipt row has the `role`
    `adopter-owned` or the `evidence` `unattributed`, since that row's `sha256` is over the adopter's own bytes
    (TOOL-dGradedGrowth-11 S1), and one whose bytes differ from the `sha256` its row records, which is over the
    bytes that landed, so a checkout that only rewrote the line endings still matches. A row's `gov_oid` is never
    compared with its `oid`: they differ on an adopter's edit that the next update still grows."""
    try:
        receipt = json.loads((top / RECEIPT_REL).read_bytes())
    except (OSError, ValueError):
        receipt = None
    if isinstance(receipt, dict) and receipt.get("mode") == "source":
        return ""
    rows = receipt.get("files") if isinstance(receipt, dict) else None
    if not isinstance(rows, list):
        return "no install receipt reads at %s, so no record says who owns the source" % RECEIPT_REL
    rows = [row for row in rows if isinstance(row, dict) and row.get("path") == rel]
    if any(row.get("role") == "adopter-owned" or row.get("evidence") == "unattributed" for row in rows):
        return ""
    held = {row["sha256"] for row in rows if isinstance(row.get("sha256"), str)}
    if not held:
        return "%s records no bytes for the source" % RECEIPT_REL
    lf = data.replace(b"\r\n", b"\n")
    if held & {hashlib.sha256(form).hexdigest() for form in (data, lf, lf.replace(b"\n", b"\r\n"))}:
        return "kit-owned source, its bytes the ones %s records" % RECEIPT_REL
    return ""


def read_base_source(top, rel, kit_rel, base):
    """The role source's bytes at `base`; b"" where the base holds the roles kit without it; None where the
    base holds no roles kit. ValueError with git's first words where a git call fails, or the bound it passed. The listing answers
    absence, since `git show` fails alike for an absent path and a lost object (TOOL-dGradedGrowth-1 S2). Git runs
    without the inherited `GIT_` variables, so `top` names the repository read (TOOL-dGradedGrowth-11 S2)."""
    def run_git(verb, *args):
        status, out, err = lib.run_bounded(["git", "-C", str(top), verb, *args], None, lib.CODE_BOUND_S, text=False,
                                           env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
        if status == "TIMEOUT":
            raise ValueError("git %s passed its %s s bound at the base" % (verb, lib.CODE_BOUND_S))
        if status:
            said = err.decode("utf-8", "replace").strip().split("\n")[0].strip()
            raise ValueError("git %s failed at the base: %s" % (verb, said or "exit %d" % status))
        return out

    anchor = pathlib.PurePosixPath(kit_rel, "roles_lib.py").as_posix()
    held = run_git("ls-tree", "--full-tree", "-z", "--name-only", base, "--", rel, anchor).split(b"\0")
    if rel.encode("utf-8") in held:
        return run_git("show", "%s:%s" % (base, rel))
    return b"" if anchor.encode("utf-8") in held else None


def measure_role_growth(root, kit_dir, p, read_base):
    """`((bytes at the base, bytes now, base sha, what the base is), "")` for the role source `p` where its growth
    is graded, else `(None, reason)`, the reason one of the closed set of seven the README's checker section lists
    (TOOL-dGradedGrowth-1 S4). Ownership is asked before any git call, so a role an adopter never edited costs
    none; `read_base` answers `(sha or None, why)`."""
    path, top = pathlib.Path(p).absolute(), pathlib.Path(root).absolute()
    if top not in path.parents:
        return None, "%s lies outside the repository at %s" % (path.as_posix(), top.as_posix())
    rel, data = path.relative_to(top).as_posix(), path.read_bytes()
    why = check_source_owned(top, rel, data)
    if why:
        return None, why
    base, why = read_base()
    if not base:
        return None, why
    try:
        was = read_base_source(top, rel, pathlib.Path(kit_dir).absolute().relative_to(top).as_posix(), base)
    except ValueError as e:
        return None, str(e)
    if was is None:
        return None, "the base %s holds no roles kit" % base[:8]
    return (measure_source_bytes(was), measure_source_bytes(data), base, why), ""


def render_cell(v):
    """One table cell: a list comma-joined, a table as `key → value` pairs, a pipe escaped."""
    if isinstance(v, dict):
        v = ", ".join("%s → %s" % kv for kv in v.items())
    elif isinstance(v, list):
        v = ", ".join(str(x) for x in v)
    return (str(v) if v not in (None, "") else "—").replace("|", "\\|")


def render_catalogue_region(roles, workflows):
    """The two tables between the region markers, in file order."""
    out =["", "**Workflows**, from `workflows.toml`:", "",
           "| " + " | ".join(WORKFLOW_KEYS) + " |", "|" + "---|" * len(WORKFLOW_KEYS)]
    out += ["| " + " | ".join(render_cell(lib.derive_stage_map(w) if k == "stages" else w.get(k))
                              for k in WORKFLOW_KEYS) + " |" for w in workflows]
    cols = ("workflow", "writes", "reads", "rules", "agent", "return")
    out += ["", "**Roles**, from `agents/*.agent.md`:", "",
            "| role | " + " | ".join(cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for slot, r in roles.items():
        keys = dict(r["keys"], agent=r["keys"].get("agent", "true"))
        out.append("| `%s` | " % slot + " | ".join(render_cell(keys.get(c)) for c in cols) + " |")
    return "\n".join(out + [""]) + "\n"


def check_catalogue_region(text, region):
    """None when the README carries the region as rendered; else what is wrong with it. `region` is
    the text from the end of the open marker to the close marker, its first byte the open line's
    newline; the lines between are the kit's `read_region` (TOOL-dLinkedLibrary-18 S6), so a doubled,
    reversed or malformed pair is named, never read."""
    try:
        held = lib.read_region(text, REGION_OPEN, REGION_CLOSE)
    except lib.RegionError as e:
        if e.rule == "absent":
            return "the catalogue region's markers are absent; restore them and run --write"
        return "the catalogue region's markers are malformed, %s; repair them and run --write" % e
    if "\n" + "".join(ln + "\n" for ln in held) != region:
        return "the catalogue region differs from a fresh render; run --write"
    return None


def read_register_field(home, name, table, field, kit_dir):
    """`(values, "")`, the string `field` of each `[[<table>]]` row of the TOML register `name` of the kit gov
    homes at `home`, the kit found from `kit_dir` through `resolve_kit_dir`; `(None, why)` where it does not
    resolve or does not read, so the join over it is a note and never a pass. The factory of a sibling kit's
    register read (TOOL-dFreeFlow-13 S4): R2's layer join reads the playbook kit's layers (TOOL-dBoundRoles-1
    S1), R17 the policy kit's catalogue key names."""
    try:
        path = lib.resolve_kit_dir(home, name, kit_dir) / name
        with open(path, "rb") as fh:
            rows = tomllib.load(fh).get(table) or []
    except LookupError as e:
        return None, str(e)
    except (OSError, tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        return None, "the %s register does not read: %s" % (table, e)
    return {r.get(field) for r in rows if isinstance(r, dict) and isinstance(r.get(field), str)}, ""


def read_unit_tags(root, kit_dir):
    """`(tags, "")`, the tag of every instruction unit the playbook kit's `read_units` reads in the
    repository at `root`, the kit found from `kit_dir` through `resolve_kit_dir` and its reader
    imported in this process; `(None, why)` where it does not resolve,
    import or read, so R9's unit join is a note and never a pass (TOOL-dBoundRoles-16 S6)."""
    try:
        kit = str(lib.resolve_kit_dir("playbook", "instruction_units.py", kit_dir))
        if kit not in sys.path:
            sys.path.insert(0, kit)
        import instruction_units  # the playbook kit's unit reader, found above
        return {u.tag for u in instruction_units.read_units(root) if u.tag}, ""
    except LookupError as e:
        return None, str(e)
    except ImportError as e:
        return None, "the playbook kit's unit reader does not import: %s" % e
    except ValueError as e:   # its UnitRowError and LevelError, a row or a git read it refuses
        return None, "the instruction units do not read: %s" % str(e).split("\n", 1)[0]


def read_compare_base(root, kit_dir):
    """`(sha or None, why)`, the revision R5's growth rule compares a role source against in the repository at `root`:
    the memory-tree kit's `coverage_join.resolve_compare_base`, reached through the loop kit's `load_tree_lib`
    (TOOL-dFurnishedOrders-42 S7). Every `GIT_` variable of this process is out for the call and put back, since that
    function's git inherits them. `(None, why)` where either kit does not load."""
    try:
        _kit, loop_lib = lib.load_loop_lib(kit_dir)
        join = loop_lib.load_tree_lib("coverage_join", ("resolve_compare_base",))
    except (LookupError, ImportError, ValueError) as e:   # the loop kit's LoopError is a ValueError
        return None, str(e).split("\n", 1)[0]
    held = {k: os.environ.pop(k) for k in list(os.environ) if k.startswith("GIT_")}
    try:
        return join.resolve_compare_base(root)
    finally:
        os.environ.update(held)


def read_scorer_instances(kit_dir):
    """`(keys, "")`, the `INSTANCES` keys of the workflows kit's `replay_scorer.py`, found from `kit_dir`
    through `resolve_kit_dir` and imported (TOOL-dFairHearing-12 S1); `(None, why)` where it does not
    resolve or import, so an experiment's scorer is a note and never a pass (TOOL-dBoundRoles-16 S4)."""
    try:
        kit = str(lib.resolve_kit_dir("workflows", "replay_scorer.py", kit_dir))
        if kit not in sys.path:
            sys.path.insert(0, kit)
        import replay_scorer  # the workflows kit's scorer factory, found above
        return set(replay_scorer.INSTANCES), ""
    except LookupError as e:
        return None, str(e)
    except (ImportError, AttributeError, SyntaxError) as e:
        return None, "the scorer factory does not import: %s" % e


def check_tracked_path(root, path):
    """True where `path`, repository-relative and forward-slashed, names one file git tracks at `root`."""
    if not isinstance(path, str) or not path.strip():
        return False
    text, why = lib.run_slot_reader(["ls-files", "--", path], root, lib.CODE_BOUND_S, program="git")
    return why is None and text.splitlines() == [path]


def check_experiment_table(table, limit, root, kit_dir, notes):
    """What is wrong with an `experiment` entry's `[workflow.experiment]` table (TOOL-dBoundRoles-16 S4),
    one string per rule it breaks: `cases` a tracked file; `variants` a non-empty list of distinct
    `seg` words; `fan` an integer from 1 to `limit`, the agent limit, or from 1 where None; exactly one
    of `scorer`, an `INSTANCES` key of `replay_scorer.py`, and `judge`, a tracked label-key file; and
    every `reruns` key `<variant>.<level>` of a listed variant and an effort level, its value an integer
    of at least 1, each variant keyed at least once. A scorer factory that does not resolve appends one
    line to `notes` instead."""
    if not isinstance(table, dict):
        return ["declares no [workflow.experiment] table, which an experiment entry owes"]
    bad = ["experiment holds the unknown key '%s'" % k for k in table if k not in EXPERIMENT_KEYS]
    if not check_tracked_path(root, table.get("cases")):
        bad.append("experiment cases %r names no tracked file" % (table.get("cases"),))
    variants = table.get("variants")
    if (not isinstance(variants, list) or not variants or len(set(map(str, variants))) != len(variants)
            or not all(isinstance(v, str) and ROW_KIND_SEG_RE.match(v) for v in variants)):
        bad.append("experiment variants %r is not a non-empty list of distinct seg words" % (variants,))
        variants = [v for v in variants if isinstance(v, str)] if isinstance(variants, list) else []
    fan = table.get("fan")
    if not isinstance(fan, int) or isinstance(fan, bool) or fan < 1 or (limit is not None and fan > limit):
        bad.append("experiment fan %r is not an integer from 1 to %s" % (
            fan, "runtime.agents-in-flight %d" % limit if limit is not None else "the agent limit"))
    if "scorer" in table and "judge" in table:
        bad.append("experiment names both scorer and judge; it names exactly one")
    elif "scorer" not in table and "judge" not in table:
        bad.append("experiment names neither scorer nor judge; it names exactly one")
    elif "scorer" in table:
        held, why = read_scorer_instances(kit_dir)
        if held is None:
            notes.append("roles: note: no scorer factory answers, so an experiment's scorer %r is not joined to "
                         "an INSTANCES key: %s" % (table["scorer"], why))
        elif table["scorer"] not in held:
            bad.append("experiment scorer %r is no INSTANCES key of replay_scorer.py, whose keys are %s"
                       % (table["scorer"], ", ".join(sorted(held))))
    elif not check_tracked_path(root, table["judge"]):
        bad.append("experiment judge %r names no tracked label-key file" % (table["judge"],))
    reruns = table.get("reruns")
    if not isinstance(reruns, dict) or not reruns:
        bad.append("experiment reruns %r is not a table keyed <variant>.<level>" % (reruns,))
        return bad
    keyed = set()
    for key, value in reruns.items():
        variant, _dot, level = key.rpartition(".")
        if variant not in variants:
            bad.append("experiment reruns key %r names the variant %r, which variants does not list" % (key, variant))
        elif level not in lib.EFFORT_LEVELS:
            bad.append("experiment reruns key %r names the level %r, not one of %s"
                       % (key, level, " ".join(lib.EFFORT_LEVELS)))
        else:
            keyed.add(variant)
        if not isinstance(value, int) or isinstance(value, bool) or value < 1:
            bad.append("experiment reruns %r is %r, not an integer of at least 1" % (key, value))
    unkeyed = [v for v in variants if v not in keyed]
    if unkeyed:
        bad.append("experiment reruns keys no level of the variant(s) %s" % ", ".join(unkeyed))
    return bad


def check_roles(root, kit_dir, write=False, scenario=None, composed=None):
    """`(defects, notes, summary)`; raises RolesError when the check is unarmed (R0). Every rule from R2 on
    grades the COMPOSITION (TOOL-dBoundRoles-20 S3): `roles_lib.build_roles` and `build_workflows` over
    gov's role files and table and the overlay's rows at HEAD, `scenario`, `{kind tag: [row]}`, the
    activated rows handed after them (S11). `composed`, where given, is filled with the two compositions."""
    root, kit_dir = pathlib.Path(root), pathlib.Path(kit_dir)
    tool_root = kit_dir.parent
    charter_path = lib.resolve_charter_path(root)
    memory_root = lib.read_conf_key(root / ".memory-tree.conf", "MEMORY_ROOT")
    if not memory_root:
        raise lib.RolesError("%s: R0 — declares no MEMORY_ROOT key, or a blank one, so no memory root "
                             "holds the stand-in waiver registry" % (root / ".memory-tree.conf").as_posix())
    doc = resolve_display_path(root, charter_path)
    charter = lib.parse_charter(lib.load_text(charter_path), doc)
    defects, notes = [], []
    if charter["shape"] == "legacy":
        notes.append("roles: note: " + lib.LEGACY_NOTE % doc)
    protocol_files = charter["protocol_files"]

    def add_defect(path, rule, what):
        defects.append("roles: %s: %s — %s" % (resolve_display_path(root, path), rule, what))

    roles, n_reads, n_rules, n_outputs, n_mandatory, cited = {}, 0, 0, 0, 0, set()
    n_never, n_unenforced = 0, 0
    layer_tags, layer_why = read_register_field("playbook", "layers.toml", "layer", "tag", kit_dir)
    if layer_tags is None:
        notes.append("roles: note: no layer register answered, so each role's layer is not joined to a row: %s"
                     % layer_why)
    by_layer, by_acts = {}, {}
    parsed = {}
    for p in sorted((kit_dir / "agents").glob("*.agent.md")):
        slot = p.name[:-len(".agent.md")]
        try:
            text = lib.load_text(p)
            keys, body = lib.parse_front_matter(resolve_display_path(root, p), text)
        except lib.RolesError as e:
            defects.append("roles: %s" % e)
            continue
        parsed[slot] = {"path": p, "keys": keys, "body": body, "text": text}
    # THE COMPOSITION (TOOL-dBoundRoles-20 S3): gov's parsed roles and the overlay's [[role]] rows, so a
    # repository's role is graded by every field rule here as gov's are; a refused composition is one defect
    # per line and gov's roles are graded alone.
    scenario = scenario or {}
    roles, said, refused = lib.build_roles(root, "HEAD", kit_dir, scenario.get("kind.role"), parsed)
    notes.extend("roles: note: %s" % n for n in said)
    defects.extend("roles: %s: R2 — the role composition is refused: %s" % (lib.OVERLAY_FILE, ln) for ln in refused)
    # S2, the field join (section 8 F9): the role kind's row schema names each front-matter key, and no other
    for what in lib.check_row_schema(kit_dir, lib.ROLE_ROW_SCHEMA, {
            r["key"]: "set" if r["shape"] in lib.SET_SHAPES else "scalar" for r in _SCHEMA}):
        add_defect(kit_dir / lib.ROLE_ROW_SCHEMA, "R2", what)
    # every role's slice tags asked in one pass first, their rows then read from what it kept
    lib.check_slices(root, sorted({e for r in roles.values() for e in lib.parse_role_slices(r["keys"].get("slices"))}),
                     kit_dir)
    role_slices, n_slices = {}, 0
    for slot, r in roles.items():
        p, keys, body, text = r["path"], r["keys"], r["body"], r.get("text", "")
        mine = r.get("origin") == "gov"
        for k in REQUIRED_ROLE_KEYS:
            if k not in keys or (k not in EMPTY_ROLE_KEYS and not keys[k]):
                add_defect(p, "R2", "front-matter key '%s' is missing" % k)
        if keys.get("return"):
            try:
                template = lib.load_return_template(keys["return"])   # a role naming a shared field is refused here
                # TOOL-dBoundRoles-26 S1, TOOL-dFurnishedOrders-15 S1: an arm is declared once in role-schema.toml and
                # rendered under every template, so a role's own `outcome` set holding its value is a second copy
                outcomes = next(t for n, t, _o in template if n == "outcome")
                for arm, table in lib.load_return_arms().items():
                    if table["outcome"] in outcomes:
                        add_defect(p, "R2", "return '%s': role %s's outcome set holds %s, which the %s arm "
                                   "[return.%s] of %s declares once for every role; drop it and return through "
                                   "the arm's %s" % (keys["return"], slot, table["outcome"], arm, arm,
                                                     lib.ROLE_SCHEMA, ", ".join(table["fields"])))
            except lib.RolesError as e:
                add_defect(p, "R2", "return '%s': %s" % (keys["return"], str(e).split(" — ", 1)[-1]))
        if keys.get("name") and keys["name"] != slot:
            add_defect(p, "R2", ("name '%s' is not the file stem '%s'" if mine else
                                 "name '%%s' is not the name '%%s' its tag %s holds" % r["tag"]) % (keys["name"], slot))
        if keys.get("writes") and keys["writes"] not in WRITES:
            add_defect(p, "R2", "writes '%s' is not one of %s" % (keys["writes"], " ".join(WRITES)))
        layer, acts = keys.get("layer"), keys.get("acts-as")
        if layer:
            by_layer[layer] = by_layer.get(layer, 0) + 1
            if not LAYER_TAG_RE.match(layer):
                add_defect(p, "R2", "layer '%s' is not a layer.<seg> tag" % layer)
            elif layer_tags is not None and layer not in layer_tags:
                add_defect(p, "R2", "layer '%s' names no [[layer]] row of the layer register" % layer)
        if acts:
            by_acts[acts] = by_acts.get(acts, 0) + 1
            if acts not in ACTS_AS:
                add_defect(p, "R2", "acts-as '%s' is not one of %s" % (acts, " ".join(ACTS_AS)))
        # TOOL-dBoundRoles-16 S5: the kinds the role runs in, each one of the five, none named twice
        shapes = lib.parse_role_shapes(keys.get("shapes"))
        off = [s for s in shapes if s not in lib.WORKFLOW_KINDS]
        if off or len(set(shapes)) != len(shapes):
            add_defect(p, "R2", "shapes '%s' is not a list of distinct kinds of %s"
                       % (keys["shapes"], " ".join(lib.WORKFLOW_KINDS)))
        # TOOL-dFurnishedOrders-5 S1: what the role re-checks, which its `## Trust` block states
        what = lib.check_role_verifies(keys.get("verifies"))
        if what:
            add_defect(p, "R2", what)
        if keys.get("agent", "true") not in ("true", "false"):
            add_defect(p, "R2", "agent '%s' is not true or false" % keys["agent"])
        if keys.get("agent", "true") == "true":
            for k in AGENT_ROLE_KEYS:
                if not keys.get(k):
                    add_defect(p, "R2", "'%s' is absent on an agent role" % k)
        # TOOL-dBoundRoles-21 S3, S4: the declared effort is a level, and `default` is no slot, since
        # `roles.effort.default` is the blanket level that `roles.effort.<role>` would read as a role
        if keys.get("effort") and keys["effort"] not in lib.EFFORT_LEVELS:
            add_defect(p, "R2", "effort '%s' is not one of %s" % (keys["effort"], " ".join(lib.EFFORT_LEVELS)))
        elif keys.get("effort"):
            # TOOL-dBoundRoles-23 S5: no role declares a level below the floor
            try:
                lib.check_effort_floor(keys["effort"], "the role %s's declared effort" % slot)
            except lib.RolesError as e:
                add_defect(p, "R2", str(e))
        if slot == "default":
            add_defect(p, "R2", "the slot 'default' is reserved: roles.effort.default is the blanket level, so "
                       "roles.effort.<role> would read a role of that name as the blanket")
        seen = set()
        for item in [x.strip() for x in keys.get("reads", "").split(",") if x.strip()]:
            n_reads += 1
            base, optional = lib.parse_read_key(item)  # either spelling, `task:title` or `field.task.title`
            if base not in lib.READ_KEYS:
                add_defect(p, "R3", "reads key '%s' is outside the vocabulary" % item)
            if base in seen:
                add_defect(p, "R3", "reads key '%s' is named twice" % base)
            if base == "card:reuse" and not optional:
                add_defect(p, "R3", "card:reuse must be optional, 'card:reuse?': that section is not on every card")
            if base == "upstream:rows" and not optional:
                add_defect(p, "R3", "upstream:rows must be optional, 'upstream:rows?': only an item naming "
                                    "upstream items is handed rows")
            seen.add(base)
        # TOOL-dFurnishedOrders-22 S2: the slots a verifier's subject arrives in, against its own reads and verifies
        for what in lib.check_role_subject(keys):
            add_defect(p, "R3", what)
        # THE SLICE JOIN (TOOL-dFurnishedOrders-8 S6), its slices kept for R5's measure of the static block
        entries = lib.parse_role_slices(keys.get("slices"))
        n_slices += len(entries)
        role_slices[slot], slice_defects, slice_notes = lib.check_slices(root, entries, kit_dir)
        for what in slice_defects:
            add_defect(p, "R3", what)
        for line in ["roles: note: %s" % n for n in slice_notes]:
            notes += [line] if line not in notes else []
        entries = [x.strip() for x in keys.get("rules", "").split(",") if x.strip()]
        n_rules += len(entries)
        cited.update(e.rstrip("?") for e in entries)
        tag_defects, tag_notes = lib.check_rule_tags(charter, keys.get("rules", ""))
        for what in tag_defects:
            add_defect(p, "R4", what)
        notes.extend("roles: note: %s: %s" % (resolve_display_path(root, p), n) for n in tag_notes)
        # A repository row carries front-matter fields alone, so R5's body arms and its static block pass it over
        # with one note (the main loop's decision of round two, its third point); its budget is still read below.
        for name in protocol_files if mine else ():
            if name in body:
                add_defect(p, "R5", "body spells the protocol file %s; name the protocol, never its file" % name)
        if mine and not body.strip():
            add_defect(p, "R5", "body is empty")
        if not mine:
            notes.append("roles: note: %s#%s: a %s row carries no body, so R5's body and static-block arms pass "
                         "it over" % (lib.OVERLAY_FILE, r["tag"], r.get("origin")))
        if any(ln.startswith(("# ", "## ")) for ln in body.split("\n")):
            add_defect(p, "R5", "body carries a '# ' or '## ' heading line")
        # THE BODY ARM (TOOL-dBoundRoles-2 S3): a limit lives in `never` with its enforcer, so a body line
        # carrying a prohibition word is one defect naming its line in the file.
        folded = text.replace("\r\n", "\n")
        first = folded.count("\n", 0, folded.find(body, lib.FRONT_MATTER_RE.match(folded).end())) + 1 if mine else 1
        for i, ln in enumerate(body.split("\n") if mine else ()):
            hit = lib.PROHIBITION_RE.search(ln)
            if hit:
                add_defect(p, "R5", "body line %d carries '%s', a limit: %r; move it to `never` as "
                           "'<limit> — <enforcer>' and keep the job in the body" % (first + i, hit.group(0), ln.strip()))
        entries = lib.parse_never_entries(keys.get("never", ""))
        n_never += len(entries)
        n_unenforced += sum(1 for _l, e in entries if e.startswith(lib.UNENFORCED_PREFIX))
        if keys.get("never"):
            never_notes = []
            for what in lib.check_never_entries(keys["never"], tool_root, never_notes):
                add_defect(p, "R13", what)
            notes.extend("roles: note: %s: %s" % (resolve_display_path(root, p), n) for n in never_notes)
        for token in sorted(set(lib.TOKEN_RE.findall(body)) - set(lib.BODY_TOKENS)):
            add_defect(p, "R5", "body carries the token %s; only %s render" % (token, " and ".join(lib.BODY_TOKENS)))
        output = keys.get("output", "")
        for token in sorted(set(lib.TOKEN_RE.findall(output)) - {lib.MEMORY_ROOT_TOKEN}):
            add_defect(p, "R14", "output carries the token %s; only %s renders" % (token, lib.MEMORY_ROOT_TOKEN))
        # Where each writer class's output lives: the library's one table, which the rendered ceiling and
        # the role index's `classes` map read too (TOOL-dBoundRoles-9 S1).
        folder = lib.WRITE_FOLDERS.get(keys.get("writes"))
        if folder:
            n_outputs += 1
            if folder not in output:
                add_defect(p, "R14", "output '%s' does not name the %s class's folder, %s"
                           % (output, keys["writes"], folder))
    files = {p.name[:-len(".agent.md")] for p in (kit_dir / "agents").glob("*.agent.md")}
    if not files:
        add_defect(kit_dir / "agents", "R1", "DEAD PROBE: no role file, so this check graded nothing")
    elif charter["shape"] == "tagged" and not cited & set(charter["rules"]):
        add_defect(charter_path, "R1", "DEAD PROBE: no role's rules cites a practice tag of "
                   "this charter, so no rule reaches any agent")
    # TOOL-dFurnishedOrders-29 S25: a role the repository excluded keeps its file, so only a file that is gone asks
    lost = [(name, slot) for name, slots in lib.ROLE_SETS.items() for slot in slots if slot not in files]
    kept_out = (lib.read_policy_setting("instructions.exclude", root) or ()) if lost else ()
    for name, slot in lost:
        if "role." + slot not in kept_out:
            add_defect(kit_dir / "roles_lib.py", "R8", "the role set %s names %s, which no role file holds, so every "
                       "render leaves it out; name the role as its file does now, or role.%s in instructions.exclude"
                       % (name, slot, slot))

    table = kit_dir / "workflows.toml"
    try:
        own_workflows = lib.load_workflows(kit_dir)
    except lib.RolesError as e:
        defects.append("roles: %s" % e)
        own_workflows = []
    if not own_workflows:
        add_defect(table, "R1", "DEAD PROBE: no workflow entry, so this check graded nothing")
    # The workflow registry is the composition's names (TOOL-dBoundRoles-20 S4): gov's entries and the
    # overlay's, never a tuple typed here; a gov entry an exclusion took out is joined to no loop row below.
    workflows, said, refused = lib.build_workflows(root, "HEAD", kit_dir, scenario.get("kind.workflow"),
                                                     own_workflows) if own_workflows else ([], [], [])
    notes.extend("roles: note: %s" % n for n in said)
    defects.extend("roles: %s: R6 — the workflow composition is refused: %s" % (lib.OVERLAY_FILE, ln)
                   for ln in refused)
    excluded = {w.get("name") for w in own_workflows} - {w.get("name") for w in workflows if "origin" not in w}
    for what in lib.check_row_schema(kit_dir, lib.WORKFLOW_ROW_SCHEMA, {
            k: "set" if k in WORKFLOW_SET_KEYS else "scalar" for k in WORKFLOW_KEYS}):
        add_defect(kit_dir / lib.WORKFLOW_ROW_SCHEMA, "R6", what)
    if composed is not None:
        composed.update(roles=roles, workflows=workflows)
    kind_rows = {}
    if workflows:
        try:
            kind_rows = lib.load_workflow_kinds(kit_dir)
        except lib.RolesError as e:
            defects.append("roles: %s" % e)
    # THE STAGE ROWS' TWO OUTSIDE READS (TOOL-dBoundRoles-22 S4, S5), each once per run: the agent limit a
    # `cap` is graded against, and the loop kit's closed set of row kinds, by its `kinds` verb.
    limit, limit_why = None, None
    try:
        limit = lib.read_agent_limit(root)
    except lib.RolesError as e:
        add_defect(table, "R9", "the agent limit does not read, so no stage cap is graded: %s" % e)
        limit_why = "refused"
    if limit is None and limit_why is None:
        limit_why = "unarmed"
        notes.append("roles: note: the stage cap arm is unarmed — no policy kit answers runtime.agents-in-flight, "
                     "so no stage row's cap is graded")
    kinds, kinds_why = None, None
    try:
        loop_kit = lib.resolve_kit_dir("loop", "upstream.py", kit_dir)
        text, why = lib.run_slot_reader([loop_kit / "upstream.py", "kinds"], root, 60, env={"PYTHONDONTWRITEBYTECODE": "1"})
        printed = [ln.strip() for ln in text.splitlines() if ln.strip()]
        if why is None and printed:
            kinds = printed
        else:
            kinds_why = "its upstream.py kinds answered no kind: %s" % (why or "it printed nothing")
    except LookupError as e:
        kinds_why = str(e)
    # THE KINDS (TOOL-dBoundRoles-16 S1, S3): each of the five named by one row, its keys known, its fan and
    # cap integers of at least 1, the cap at or under the agent limit, and `experiment`'s taken from its
    # entry's table; a cap a row takes from its kind is bounded here, once, and never again per row.
    def check_twin_value(at, value):
        if value != "never" and not (isinstance(value, str) and POLICY_KEY_RE.match(value)):
            add_defect(table, "R9", "%s twin %r is neither never nor a dotted policy key" % (at, value))
    for name, row in kind_rows.items():
        at = "kind row '%s'" % name
        if name not in lib.WORKFLOW_KINDS:
            add_defect(table, "R9", "%s names no kind of %s" % (at, " ".join(lib.WORKFLOW_KINDS)))
        for k in row:
            if k not in KIND_ROW_KEYS:
                add_defect(table, "R9", "%s has an unknown key '%s'" % (at, k))
        for field in ("fan", "cap"):
            v = row.get(field)
            if name == "experiment":
                if field in row:
                    add_defect(table, "R9", "%s carries %s; an experiment takes both from its entry's table's fan"
                               % (at, field))
            elif not isinstance(v, int) or isinstance(v, bool) or v < 1:
                add_defect(table, "R9", "%s: %s %r is not an integer of at least 1" % (at, field, v))
        if row.get("merge") not in MERGES:
            add_defect(table, "R9", "%s merge %r is not one of %s" % (at, row.get("merge"), " ".join(MERGES)))
        check_twin_value(at, row.get("twin"))
        cap = row.get("cap")
        if limit is not None and isinstance(cap, int) and not isinstance(cap, bool) and cap > limit:
            add_defect(table, "R9", "%s caps %d agents, above runtime.agents-in-flight %d" % (at, cap, limit))
    for name in lib.WORKFLOW_KINDS:
        if workflows and name not in kind_rows:
            add_defect(table, "R9", "no [[kind]] row declares the kind '%s'" % name)
    unit_tags, unit_why = read_unit_tags(root, kit_dir)
    if unit_tags is None:
        notes.append("roles: note: the unit join is unarmed — no playbook kit reads the instruction units, so "
                     "no checklist or orientation tag is joined to a declared unit: %s" % unit_why)
    named_units, by_kind = set(), {}
    stage_kinds = {}   # (slot, kind) -> the stages a role runs in under a kind its `shapes` does not declare
    table_names = {w.get("name") for w in workflows}
    n_stage_rows, kinds_noted = 0, False
    by_name = {}
    for i, w in enumerate(workflows, 1):
        where = "entry %d (%s)" % (i, w.get("name", "unnamed"))
        for k in w:
            if k not in WORKFLOW_KEYS and not ("origin" in w and k in COMPOSED_KEYS):
                add_defect(table, "R6", "%s has an unknown key '%s'" % (where, k))
        lists_role = isinstance(w.get("roles"), list) and bool(w["roles"])
        for k in WORKFLOW_KEYS:
            if k not in OPTIONAL_WORKFLOW_KEYS and (lists_role or k not in SHAPE_KEYS) and k not in w:
                add_defect(table, "R6", "%s is missing key '%s'" % (where, k))
        name = w.get("name")
        if "origin" in w and name != lib.derive_repository_slot(w.get("tag")):
            add_defect(table, "R6", "%s, the %s entry %s, names %r, not the name its tag holds"
                       % (where, w["origin"], w.get("tag"), name))
        elif name in by_name:
            add_defect(table, "R6", "%s repeats the name '%s'" % (where, name))
        else:
            by_name[name] = w
        if "driver" in w and w["driver"] not in DRIVERS:
            add_defect(table, "R6", "%s driver %r is not one of %s" % (where, w["driver"], " ".join(DRIVERS)))
        trig = w.get("trigger")
        if "trigger" in w and (not isinstance(trig, str) or not trig.strip() or "\n" in trig):
            add_defect(table, "R6", "%s trigger is not one non-empty line" % where)
        if "enforced-by" in w and not w["enforced-by"]:
            add_defect(table, "R6", "%s enforced-by is empty" % where)
        listed = w.get("roles", [])
        if not isinstance(listed, list) or not all(isinstance(x, str) for x in listed):
            add_defect(table, "R6", "%s roles is not a list of slot keys" % where)
            listed = []
        for slot in listed:
            if slot not in roles:
                add_defect(table, "R8", "%s lists '%s', which names no role file" % (where, slot))
        if w.get("driver") in ("agent", "workflow") and not listed:
            add_defect(table, "R8", "%s is driven by '%s' and names no role" % (where, w["driver"]))
        # THE SHAPE (TOOL-dBoundRoles-16 S2, S4, S6): the kind a row of the kinds, each unit tag a declared
        # unit, the merge and twin rule, `of` on a twin entry alone, the experiment table on an experiment's.
        kind = w.get("kind")
        if "kind" in w:
            if not isinstance(kind, str) or kind not in kind_rows:
                add_defect(table, "R9", "%s kind %r names no [[kind]] row" % (where, kind))
            else:
                by_kind[kind] = by_kind.get(kind, 0) + 1
        for field in ("checklist", "orientation"):
            tag = w.get(field)
            if field not in w or tag == "none":
                continue
            if not isinstance(tag, str) or not UNIT_TAG_RE.match(tag):
                add_defect(table, "R9", "%s %s %r is neither none nor a unit.<seg> tag" % (where, field, tag))
            elif unit_tags is not None and tag not in unit_tags:
                add_defect(table, "R9", "%s %s '%s' names no declared unit of the instruction units"
                           % (where, field, tag))
            elif unit_tags is not None:
                named_units.add(tag)
        if "merge" in w and w["merge"] not in MERGES:
            add_defect(table, "R9", "%s merge %r is not one of %s" % (where, w["merge"], " ".join(MERGES)))
        if "twin" in w:
            check_twin_value(where, w["twin"])
        if kind == "twin":
            if not isinstance(w.get("of"), str) or w["of"] not in table_names or w["of"] == w.get("name"):
                add_defect(table, "R9", "%s is a twin entry and its of %r names no other entry"
                           % (where, w.get("of")))
        elif "of" in w:
            add_defect(table, "R9", "%s carries of on a %r entry; only a twin entry runs another twice" % (where, kind))
        if kind == "experiment":
            for what in check_experiment_table(w.get("experiment"), limit, root, kit_dir, notes):
                add_defect(table, "R9", "%s %s" % (where, what))
        elif "experiment" in w:
            add_defect(table, "R9", "%s carries a [workflow.experiment] table on a %r entry" % (where, kind))
        if w.get("driver") == "workflow":
            harness = w.get("harness", "")
            if not isinstance(harness, str) or not JS_HARNESS_RE.match(harness):
                add_defect(table, "R9", "%s harness %r is not a {prefix}/<home>/<file>.js path" % (where, harness))
            else:
                _, held = lib.resolve_harness_path(tool_root, harness)
                if not held:
                    notes.append("roles: note: %s harness %s is not held by this tree" % (where, harness))
        stages = w.get("stages")
        if stages is None:
            if w.get("driver") == "workflow":
                add_defect(table, "R9", "%s is driven by a workflow and declares no [[workflow.stages]] row, "
                           "so no harness stage takes a role" % where)
        elif w.get("driver") != "workflow":
            add_defect(table, "R9", "%s carries stage rows on a '%s' driver" % (where, w.get("driver")))
        elif not isinstance(stages, list) or not stages or not all(isinstance(r, dict) for r in stages):
            add_defect(table, "R9", "%s stages is not a non-empty array of [[workflow.stages]] tables" % where)
        else:
            seen_keys = set()
            for raw, row in zip(stages, lib.derive_stage_rows(w, kind_rows)):
                n_stage_rows += 1
                key = row.get("key")
                stage = "%s stage %s" % (where, key if isinstance(key, str) else repr(key))
                if not isinstance(key, str) or not STAGE_KEY_RE.match(key):
                    add_defect(table, "R9", "%s: key %r does not match %s" % (stage, key, STAGE_KEY_RE.pattern))
                elif key in seen_keys:
                    add_defect(table, "R9", "%s: the key is repeated in its entry" % stage)
                seen_keys.add(key if isinstance(key, str) else None)
                slot = row.get("role")
                if slot not in listed:
                    add_defect(table, "R9", "%s maps to %r, which its roles do not list" % (stage, slot))
                elif slot in roles and roles[slot]["keys"].get("agent", "true") == "false":
                    add_defect(table, "R9", "%s maps to '%s', an agent: false role" % (stage, slot))
                # TOOL-dBoundRoles-16 S2, S5: the row's kind, its own else its entry's, is a kind its role
                # declares; a role that declares none is R2's, so it is named once
                row_kind = row.get("kind")
                if "kind" in raw and (not isinstance(raw["kind"], str) or raw["kind"] not in kind_rows):
                    add_defect(table, "R9", "%s: kind %r names no [[kind]] row" % (stage, raw["kind"]))
                elif (isinstance(row_kind, str) and row_kind in kind_rows and slot in listed and slot in roles
                      and roles[slot]["keys"].get("shapes")
                      and row_kind not in lib.parse_role_shapes(roles[slot]["keys"]["shapes"])):
                    stage_kinds.setdefault((slot, row_kind), []).append("%s.%s" % (w.get("name"), key))
                for field in ("fan", "cap"):
                    v = row.get(field)
                    if not isinstance(v, int) or isinstance(v, bool) or v < 1:
                        add_defect(table, "R9", "%s: %s %r is not an integer of at least 1" % (stage, field, v))
                if row.get("effort") not in lib.EFFORT_LEVELS:
                    add_defect(table, "R9", "%s: effort %r is not one of %s"
                               % (stage, row.get("effort"), " ".join(lib.EFFORT_LEVELS)))
                else:
                    # TOOL-dBoundRoles-43 S49: the stage row's own level, step 5 of the effort order, held to
                    # the floor as the house file's (R12) and the role's declared level (R2) are
                    try:
                        lib.check_effort_floor(row["effort"], "the stage row %s's own effort" % stage)
                    except lib.RolesError as e:
                        add_defect(table, "R9", str(e))
                for field in ("receives", "returns"):
                    v = row.get(field)
                    if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
                        add_defect(table, "R9", "%s: %s %r is not a list of row kinds" % (stage, field, v))
                        continue
                    if kinds is None and v and not kinds_noted:
                        kinds_noted = True
                        notes.append("roles: note: no loop kit prints its row kinds, so each stage row's "
                                     "receives and returns are graded by the seg shape alone: %s" % kinds_why)
                    off = [x for x in v if (x not in kinds if kinds is not None else not ROW_KIND_SEG_RE.match(x))]
                    if off:
                        add_defect(table, "R9", "%s: %s holds %s, outside the row kinds %s" % (
                            stage, field, ", ".join(repr(x) for x in off),
                            " ".join(kinds) if kinds is not None else "(the seg shape %s)" % ROW_KIND_SEG_RE.pattern))
                cap = raw.get("cap")   # a cap the row's kind gives it is bounded at its [[kind]] row
                if limit is not None and isinstance(cap, int) and not isinstance(cap, bool) and cap > limit:
                    add_defect(table, "R9", "%s caps %d agents, above runtime.agents-in-flight %d" % (stage, cap, limit))
    for (slot, kind), at in stage_kinds.items():
        add_defect(roles[slot]["path"], "R9", "shapes '%s' does not declare the kind '%s', which its stage(s) %s "
                   "run in" % (roles[slot]["keys"]["shapes"], kind, ", ".join(at)))
    # THE JOIN WITH THE LOOP DEFINITION, both ways (TOOL-dDeclaredLoop-1): a workflow's order and step
    # are written there alone, so each gov workflow here has one row there and each row there names one here.
    # It is the one walk refusing a missing gov entry, by the loop definition's own names and never a tuple
    # typed here (TOOL-dBoundRoles-20 S4); a repository's entry is placed by no gov loop row, and a gov entry
    # `instructions.exclude` took out is owed by none.
    if workflows:
        try:
            placed = lib.read_workflow_order(kit_dir)
        except lib.RolesError as e:
            add_defect(table, "R6", str(e))
        else:
            for name, w in by_name.items():
                if name not in placed and "origin" not in w:
                    add_defect(table, "R6", "the workflow '%s' has no [[workflow]] row in the loop "
                               "definition, so no loop row places it" % name)
            for name in placed:
                if name not in by_name and name not in excluded:
                    add_defect(table, "R6", "the loop definition's [[workflow]] row '%s' names no "
                               "workflow of this table" % name)

    listed_anywhere = {s for w in workflows if isinstance(w.get("roles"), list) for s in w["roles"]}
    for slot, r in roles.items():
        wf = r["keys"].get("workflow")
        if wf and wf not in by_name:
            add_defect(r["path"], "R7", "workflow '%s' names no entry in workflows.toml" % wf)
        elif wf and slot not in by_name[wf].get("roles", []):
            add_defect(r["path"], "R7", "the '%s' entry's roles does not list %s" % (wf, slot))
        value = r["keys"].get("mandatory", "")
        for token in sorted(set(lib.TOKEN_RE.findall(value)) - {lib.MEMORY_ROOT_TOKEN}):
            add_defect(r["path"], "R13", "mandatory carries the token %s; only %s renders"
                       % (token, lib.MEMORY_ROOT_TOKEN))
        if not value or NOT_MANDATORY_RE.match(value) or wf not in by_name:
            continue
        n_mandatory += 1
        enforced = by_name[wf].get("enforced-by")
        hooked = isinstance(enforced, list) and any(
            isinstance(e, str) and HOOK_ENTRY_RE.match(e) for e in enforced)
        if not hooked and not UNENFORCED_RE.search(value):
            add_defect(r["path"], "R13", "mandatory '%s' calls this role mandatory, and the '%s' entry's "
                       "enforced-by names no hook; name the hook script there, or say 'unenforced — <why>' "
                       "in the value" % (value, wf))
    unlisted = {s for s, r in roles.items() if r.get("origin") == "gov"} - listed_anywhere
    for slot in sorted(unlisted):
        add_defect(kit_dir / "agents" / (slot + ".agent.md"), "R8", "no workflow entry lists this role")
    # THE MATRIX ARM (TOOL-dBoundRoles-20 S7): every composed role acting as `item` acts somewhere, listed by
    # a composed entry or named by a composed item's actor; a gov role R8 named above is not named twice. The
    # items are composed only where a role is listed by no entry, and a composition that does not answer
    # leaves the entries alone to grade it, one note saying so.
    idle = lib.check_role_acts({s: r for s, r in roles.items() if s not in unlisted}, (), workflows)
    if idle:
        code, payload, lines = lib.read_kind_composition(root, "HEAD", "item", None, kit_dir)
        if code == 1:
            defects.extend("roles: %s: R8 — the item composition is refused: %s" % (lib.OVERLAY_FILE, ln)
                           for ln in lines)
        elif code:
            notes.append("roles: note: the item composition is unarmed, so a role's acts are read from the "
                         "workflow entries alone: %s" % " | ".join(lines))
        idle = lib.check_role_acts({s: r for s, r in roles.items() if s not in unlisted},
                                   (payload or {}).get("rows") or (), workflows)
    for what in idle:
        add_defect(root / lib.OVERLAY_FILE, "R8", what)

    # R10 (TOOL-dBoundRoles-19 S4): the overlay's level-5 units selecting a role, each named by its tag; a house
    # text file the kit still holds is read by no render, so it is one note naming the step that moves it.
    overlays = {}
    ov_path = root / lib.OVERLAY_FILE
    try:
        role_units = lib.read_role_units(root, kit_dir)
    except lib.RolesError as e:
        role_units = ()
        add_defect(ov_path, "R10", str(e).split(": ", 1)[-1])
    for unit, text in role_units:
        overlays[unit.tag] = len(text.encode("utf-8"))
        for entry in unit.scope:
            if entry.startswith(lib.ROLE_TAG) and entry[len(lib.ROLE_TAG):] not in files:
                add_defect(ov_path, "R10", "%s selects %s, which no role file defines: there is no agents/%s.agent.md"
                           % (unit.tag, entry, entry[len(lib.ROLE_TAG):]))
        if any(ln.startswith(("# ", "## ")) for ln in text.split("\n")):
            add_defect(ov_path, "R10", "%s carries a '# ' or '## ' heading line" % unit.tag)
        for token in sorted(set(lib.TOKEN_RE.findall(text)) - {lib.MEMORY_ROOT_TOKEN}):
            add_defect(ov_path, "R10", "%s carries the token %s; only %s renders" % (unit.tag, token, lib.MEMORY_ROOT_TOKEN))
        for name in protocol_files:
            if name in text:
                add_defect(ov_path, "R10", "%s spells the protocol file %s; name the protocol, never its file"
                           % (unit.tag, name))
    for p in sorted((kit_dir / "house").glob("*.md")):
        notes.append("roles: note: %s is a house text file no render reads; the upgrade step %s moves it into %s"
                     % (resolve_display_path(root, p), lib.HOUSE_STEP, lib.OVERLAY_FILE))

    granted = {}
    try:
        policy_notes = []
        granted = lib.load_policy(kit_dir, roles, workflows, policy_notes).get("gates", {})
        notes.extend("roles: note: %s" % n for n in policy_notes)
    except lib.RolesError as e:
        defects.extend("roles: %s" % ln for ln in str(e).split("\n"))

    # R5's BUDGET (TOOL-dBoundRoles-15 S3): every role's whole static block, as `render_agent_file` composes
    # it, against its `budget`. THE SWITCH (TOOL-dGroundRules-9): `role-body` is a family cap, so the policy
    # kit is asked only its mode, once, at the first block over its budget. Under `warn` the breach is a
    # BUDGET WARN line and no defect; R5's other defects never move.
    try:
        rows = lib.load_document_registry(kit_dir)
    except LookupError:   # no playbook kit: the block renders unranked, as the agent file does
        rows = None
    except lib.RolesError as e:
        rows = False
        defects.append("roles: %s; R5 measures no static block" % e)
    slice_mode, posture = lib.SLICE_MODES[0], lib.ROLE_POSTURE
    try:
        slice_mode = lib.read_slice_mode(root)
        posture = lib.read_role_posture(root)   # TOOL-dFurnishedOrders-5 S3: the `## Trust` block's two keys
    except lib.RolesError as e:
        rows = False
        defects.append("roles: %s; R5 measures no static block" % e)
    body_mode = None  # the `role-body` cap's (mode, rule), asked at the first block over its budget
    # TOOL-dFreeFlow-14 S5 - THE GROWTH RULE under `warn`: a role over its budget whose source the repository
    # owns and grew since the compare base is a defect. `measure_role_growth` says who owns it and why growth
    # is not graded, so an install or update of the kit is never a defect (TOOL-dGradedGrowth-1). The base is
    # read once, at the first role that needs it, by `read_compare_base`. WHAT IT DOES NOT CHECK:
    # growth through the charter excerpt or a rules line, which no role diff makes; a diff raising a budget
    # beside the growth it covers, which is the explicit act the defect asks for; growth an update merged into
    # an adopter's file, its receipt row re-stamped, until the adopter edits it again; a local edit the adoption
    # recorded as gov's, the file adopted with `--pin` or while the edit was unstaged, until its next edit, though
    # a row reading `adopter-owned` or `unattributed` makes the file the adopter's (TOOL-dGradedGrowth-11 S3); a
    # kit directory moved since the base, which reads as a base holding no roles kit; or a receipt the same diff
    # edits.
    @functools.cache
    def read_base():
        """The compare base, read at most once a run."""
        return read_compare_base(root, kit_dir)

    # TOOL-dFurnishedOrders-9 S5: each block below holds the role's items, so a loop kit whose matrix does not answer
    # is one defect here, and not a budget passed over in silence at every role
    try:
        lib.read_item_matrix(kit_dir)
    except lib.RolesError as e:
        defects.append("roles: R5 — %s" % e)
    for slot, r in roles.items() if rows is not False else ():
        p = r["path"]
        try:
            budget = lib.read_role_budget(r)
        except lib.RolesError as e:
            add_defect(p, "R5", str(e).split(" — ", 1)[-1])
            continue
        if budget is None:
            add_defect(p, "R5", "slot '%s' declares no budget, so its static block has no ceiling" % slot)
            continue
        if r.get("origin") != "gov":
            continue   # a repository row renders no static block, its note above; its budget is graded as written
        try:
            block = lib.render_static_block(kit_dir, slot, r, memory_root, charter, None, granted.get(slot, ()),
                                            (), rows, doc, role_slices[slot], slice_mode, posture)
        except lib.RolesError:
            continue   # a rules tag or a body token that does not render: R4's or R5's defect, named above
        size = len(block.replace("\r", "").encode("utf-8"))
        if size <= budget:
            continue
        if body_mode is None:
            body_mode = lib.read_cap_answer("role-body", root, kit_dir)[1:]
        if body_mode[0] == "warn":
            # The runner's `gate-warn` marker on the warning's next line, inside its own note, so it prints
            # where the notes print (TOOL-dWitnessedBar-29 S2).
            shown = resolve_display_path(root, p)
            growth, why = measure_role_growth(root, kit_dir, p, read_base)
            if growth and growth[1] > growth[0]:
                add_defect(p, "R5", "static block is %d bytes, over its %d-byte ceiling, and its source grew from %d "
                           "to %d bytes since %s (%s): trim it or raise its budget"
                           % (size, budget, growth[0], growth[1], growth[2][:8], growth[3]))
                continue
            notes.append("BUDGET WARN — role-body · %s · %d bytes over %d · %s" % (shown, size, budget, body_mode[1])
                         + ("" if growth else "; growth not graded: %s" % why)
                         + "\n" + lib.render_warn_marker(shown, "role-body · %d bytes over %d" % (size, budget)))
        else:
            add_defect(p, "R5", "static block is %d bytes, over its %d-byte ceiling (%s)" % (size, budget, body_mode[1]))

    # R15 — the owner's stand-in waiver rows joined with the declarations, both ways (TOOL-aOrientedCast-19).
    waivers, bad = lib.load_stand_in_waivers(root, memory_root, roles)
    declared, scan_bad = lib.scan_stand_in_declarations(root, memory_root)
    defects.extend("roles: %s" % ln for ln in bad + scan_bad)
    registry = (pathlib.Path(memory_root) / "project" / lib.STAND_IN_WAIVER).as_posix()
    for d in declared:
        if (d["build"], d["role"]) not in waivers:
            add_defect(root / d["path"], "R15", "no waiver row in %s covers this stand-in for role %s in "
                       "build %s" % (registry, d["role"], d["build"]))
    held = {(d["build"], d["role"]) for d in declared}
    for (build, role), w in waivers.items():
        if (build, role) not in held:
            defects.append("roles: %s:%d: R15 — stale: it covers no stand-in declaration of role %s "
                           "under %s/builds/%s/prompts/" % (registry, w["line"], role, memory_root, build))
        notes.append("roles: note: stand-in waiver %s owner %s %s %s — %s"
                     % (w["date"], w["who"], role, build, w["reason"]))

    # R16 — every work order's marker carries `item=`, every return names the work order it answers
    # (TOOL-dBoundRoles-17 S5), the paths the legacy home lists skipped.
    r16_defects, r16_notes, r16_summary = check_work_orders(root, kit_dir, memory_root)
    defects.extend(r16_defects)
    notes.extend(r16_notes)

    # R17 — every policy key gov's own text of a role cites is handed on each route that spawns the role: by
    # `handoff.py render` through `lib.HANDED_POLICY_KEYS`, read at call time, and by each held workflow harness a
    # stage row of the role names, which spells it; and the tuple both ways against the catalogue and the citations
    # of every role file gov ships (TOOL-dFreeFlow-13 S3). An overlay unit's text is the repository's, so a key it
    # cites that a route does not hand is a note naming the unit, never a defect (TOOL-dGradedGrowth-2 S4).
    catalogue, catalogue_why = read_register_field("policy", "catalogue.toml", "key", "name", kit_dir)
    if catalogue is None:
        notes.append("roles: note: R17 unarmed — %s, so no policy key a role cites is graded" % catalogue_why)
        r17_summary = "R17 unarmed"
    else:
        # `cited_keys` is read from every role file gov ships, one the repository excludes included, so an exclusion
        # reds no tuple member (S5); `citations` and `unit_cites` from the roles the composition holds.
        keys, cited_keys, citations, unit_cites, n_routes = sorted(catalogue), set(), [], {}, 0
        for slot in parsed:
            try:
                body, units, fields = lib.read_role_parts(kit_dir, slot, memory_root, granted.get(slot, ()),
                                                           posture)
            except lib.RolesError:
                continue   # a role that does not render: R5's skip, its defect named above
            found = lib.scan_cited_keys(body + "\n\n" + fields, keys)
            cited_keys.update(found)
            if roles.get(slot, {}).get("origin") != "gov":
                continue   # out of the composition, so no route spawns it
            citations += [(slot, key) for key in found]
            for unit, unit_text in units:   # (tag, key) -> the roles it reaches, then the routes not handing it
                for key in lib.scan_cited_keys(unit_text, keys):
                    unit_cites.setdefault((unit.tag, key), ([], []))[0].append(slot)
        for (_tag, key), (slots, unhanded) in unit_cites.items():
            unhanded += ["handoff.py render to %s" % s for s in slots if key not in lib.HANDED_POLICY_KEYS]
        for slot, key in citations:
            n_routes += 1
            if key not in lib.HANDED_POLICY_KEYS:
                add_defect(roles[slot]["path"], "R17", "cites the policy key `%s`, which handoff.py render does not "
                           "hand: roles_lib.HANDED_POLICY_KEYS does not hold it" % key)
        for w in workflows:
            harness, stages = w.get("harness"), w.get("stages")
            if (w.get("driver") != "workflow" or not isinstance(harness, str) or not JS_HARNESS_RE.match(harness)
                    or not isinstance(stages, list)):
                continue
            path, held = lib.resolve_harness_path(tool_root, harness)
            if not held:
                continue   # R9's note
            spawned = {}
            for row in stages:
                if isinstance(row, dict) and isinstance(row.get("role"), str):
                    spawned.setdefault(row["role"], row.get("key"))
            graded = [(slot, key) for slot, key in citations if slot in spawned]
            text = lib.load_text(path) if graded or unit_cites else ""
            for slot, key in graded:
                n_routes += 1
                if key not in text:
                    add_defect(path, "R17", "the workflow %s spawns %s as stage %s, whose text cites the policy key "
                               "`%s`, and this harness never spells it" % (w.get("name"), slot, spawned[slot], key))
            for (_tag, key), (slots, unhanded) in unit_cites.items():
                unhanded += ["the workflow %s to %s" % (w.get("name"), s) for s in slots
                             if s in spawned and key not in text]
        for (tag, key), (_slots, unhanded) in unit_cites.items():
            if unhanded:
                notes.append("roles: note: %s#%s cites the policy key `%s`, whose value is not handed by %s; state "
                             "the value in the unit's own text" % (lib.OVERLAY_FILE, tag, key, ", ".join(unhanded)))
        for key in lib.HANDED_POLICY_KEYS:
            if key not in catalogue:
                add_defect(lib.__file__, "R17", "HANDED_POLICY_KEYS holds `%s`, which names no key of the policy "
                           "catalogue" % key)
            elif key not in cited_keys:
                add_defect(lib.__file__, "R17", "HANDED_POLICY_KEYS holds `%s`, which no citation names: no gov "
                           "role's text cites it, so no render hands it" % key)
        r17_summary = "R17 %d citation(s) over %d route(s)" % (len(citations), n_routes)

    # R18 — the kickoff kit's brief sub-heads and the `brief` read family name each other (TOOL-dTwinnedHeads-1),
    # the `reads` taken from every role file gov ships, so an exclusion reds no key.
    r18_defects, r18_notes, r18_summary = check_brief_heads(root, kit_dir, {
        lib.parse_read_key(x)[0] for r in parsed.values() for x in r["keys"].get("reads", "").split(",") if x.strip()})
    defects.extend(r18_defects)
    notes.extend(r18_notes)

    # R19 — a role that commits product is told to close its pass by the kit's one command (TOOL-aStraightErrand-1).
    r19_defects, n_product = check_closing_command(kit_dir, parsed)
    for p, what in r19_defects:
        add_defect(p, "R19", what)
    if not n_product:
        notes.append("roles: note: R19 unarmed — no role file the kit ships writes product, so none is graded")

    readme = kit_dir / "README.md"
    region = render_catalogue_region(parsed, own_workflows)   # the kit's README renders gov's own catalogue
    text = lib.load_text(readme) if readme.is_file() else ""
    if write:
        try:   # `set_region` scans the pair before it writes, so a bad one writes nothing
            text = lib.set_region(text, REGION_OPEN, REGION_CLOSE, region[1:])   # past the open's newline
            with open(readme, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
        except lib.RegionError:
            pass   # check_catalogue_region below names the pair
    problem = check_catalogue_region(text, region)
    if problem:
        add_defect(readme, "R11", problem)

    summary = ("roles: graded %d roles, %d role units, %d workflows (by kind %s; %s), %d stage rows against "
               "runtime.agents-in-flight %s, %d reads keys, %d slices, %d mandatory roles, "
               "%d writer outputs, %d never entries (%d unenforced), %d rule tags and %d protocol file "
               "names against %s, a %s charter; roles by layer %s, by acts-as %s; "
               "role unit bytes %s; %d stand-in waiver(s), %d stand-in declaration(s); %s; %s; %s; R19 %d product role(s); %d defect(s)" % (
                   len(files) + sum(1 for r in roles.values() if r.get("origin") != "gov"), len(overlays),
                   len(workflows),
                   ", ".join("%s=%d" % kv for kv in sorted(by_kind.items())) or "none",
                   "%d unit tag(s) resolved" % len(named_units) if unit_tags is not None else "units unarmed",
                   n_stage_rows,
                   limit if limit is not None else limit_why, n_reads, n_slices, n_mandatory, n_outputs, n_never,
                   n_unenforced, n_rules,
                   len(protocol_files), doc,
                   "tagged" if charter["shape"] == "tagged" else "pre-tag",
                   ", ".join("%s=%d" % kv for kv in sorted(by_layer.items())) or "none",
                   ", ".join("%s=%d" % kv for kv in sorted(by_acts.items())) or "none",
                   ", ".join("%s=%d" % kv for kv in overlays.items()) or "none",
                   len(waivers), len(declared), r16_summary, r17_summary, r18_summary, n_product, len(defects)))
    return defects, notes, summary


def derive_legacy_seed_command(root, kit_dir, memory_root):
    """The one command that seeds the work-order legacy home: the memory-tree kit's unregistered seed
    form, its copy found by `resolve_kit_dir` beside this kit, running `--legacy-rows` of this script
    (TOOL-dBoundRoles-17 S6). A memory-tree kit that does not resolve is named by its home."""
    try:
        ledger = resolve_display_path(root, lib.resolve_kit_dir("memory-tree", "legacy_ledger.py", kit_dir)
                                      / "legacy_ledger.py")
    except LookupError:
        ledger = "<the memory-tree kit>/legacy_ledger.py"
    return ("python %s seed --home %s/project/%s -- python %s/check_roles.py --legacy-rows --out {out}"
            % (ledger, memory_root, lib.WORK_ORDER_LEGACY, resolve_display_path(root, kit_dir)))


def check_work_orders(root, kit_dir, memory_root):
    """`(defects, notes, summary)` of R16 (TOOL-dBoundRoles-17 S5): every offence
    `roles_lib.scan_work_orders` finds whose path the legacy home does not list, one `roles: <path>: R16
    — <what>` line each; the summary counts the handoffs and returns graded, the home's rows and its
    stale rows, a row naming a path that no longer offends, which is counted and never red. With no
    home, or an unarmed one, one `roles: note: R16 unarmed` line names the seed command and nothing
    is graded."""
    rows, why = lib.read_work_order_legacy(root, memory_root)
    if rows is None:
        return [], ["roles: note: R16 unarmed — %s, so no work order or return is graded; seed the legacy "
                    "population once with: %s" % (why, derive_legacy_seed_command(root, kit_dir, memory_root))], \
            "R16 unarmed, 0 handoff(s) and 0 return(s) graded"
    slots = sorted(p.name[:-len(".agent.md")] for p in (pathlib.Path(kit_dir) / "agents").glob("*.agent.md"))
    found, counts = lib.scan_work_orders(root, memory_root, slots)
    offending = {rel for rel, _what in found}
    defects = ["roles: %s: R16 — %s" % (rel, what) for rel, what in found if rel not in rows]
    stale = len(rows - offending)
    return defects, [], ("R16 %d handoff(s) and %d return(s) graded, %d legacy row(s), %d stale"
                         % (counts["handoffs"], counts["returns"], len(rows), stale))


def check_brief_heads(root, kit_dir, reads):
    """`(defects, notes, summary)` of R18 (TOOL-dTwinnedHeads-1): the sub-heads the kickoff checker's
    `--brief-skeleton` prints under `## The brief`, joined both ways with `lib.READ_FAMILIES["brief"]` by the
    lower-cased match `handoff.extract_brief_section` uses, `prompt` with the `## The prompt` section, and
    `lib.UNHANDED_BRIEF_HEADS` declaring each sub-head no role is handed. `reads` is the set of native keys the
    role files gov ships name. With no checker or no bash, one unarmed note and nothing graded; a checker that
    fails, does not answer or prints no sub-head is one defect, since a run that read nothing is no pass."""
    import handoff  # noqa: PLC0415 — it imports this module lazily too, so neither load waits on the other
    checker = handoff.resolve_kickoff_checker(root, kit_dir)
    bash = handoff.resolve_bash() if checker is not None else None
    if bash is None:
        why = ("no kickoff checker resolves, or the index tracks more than one" if checker is None
               else "no bash runs the kickoff checker")
        return [], ["roles: note: R18 unarmed — %s, so no brief sub-head is graded" % why], "R18 unarmed"
    verb, nothing = "--brief-skeleton", "R18 graded nothing"
    checker_rel, lib_rel = resolve_display_path(root, checker), resolve_display_path(root, lib.__file__)
    defects = []

    def add_defect(path, what):
        """Add one R18 line opening with `path`, the file holding the item with no partner."""
        defects.append("roles: %s: R18 — %s" % (path, what))

    try:
        r = handoff.run_kickoff_checker(root, bash, checker, verb)
    except (OSError, subprocess.TimeoutExpired) as e:
        add_defect(checker_rel, "%s did not answer, so nothing was graded: %s" % (verb, e))
        return defects, [], nothing
    if r.returncode != 0:
        add_defect(checker_rel, "%s exited %d, so nothing was graded" % (verb, r.returncode))
        return defects, [], nothing
    heads, in_brief, has_prompt = [], False, False
    for line in r.stdout.split("\n"):
        if line.startswith("## "):
            in_brief = line.rstrip() == "## The brief"
            has_prompt = has_prompt or line.rstrip() == "## The prompt"
        elif in_brief and line.startswith("### "):
            heads.append(line[4:].strip())
    if not heads:
        add_defect(checker_rel, "%s printed no sub-head under `## The brief`, so nothing was graded" % verb)
        return defects, [], nothing
    keys, unhanded = lib.READ_FAMILIES["brief"], lib.UNHANDED_BRIEF_HEADS
    written, declared = {h.lower() for h in heads}, {h.lower() for h in unhanded}
    for head in heads:
        # `prompt` is read from its own section, so no key and no declaration hands on a sub-head of that name
        if head.lower() == "prompt":
            add_defect(checker_rel, "the brief sub-head `### %s` is handed to no role, and no key or declaration "
                       "changes that, since `prompt` is read from `## The prompt`: remove this sub-head; under "
                       "another name it is graded as any new one" % head)
        elif head.lower() not in keys and head.lower() not in declared:
            add_defect(checker_rel, "the brief sub-head `### %s` is handed to no role: add its key to READ_FAMILIES "
                       "in %s and to a role's `reads`, or declare it with its reason in UNHANDED_BRIEF_HEADS there"
                       % (head, lib_rel))
    for key in keys:
        if not (has_prompt if key == "prompt" else key in written):
            add_defect(lib_rel, "READ_FAMILIES holds the brief key `%s`, and the skeleton %s prints has no `%s`"
                       % (key, checker_rel, "## The prompt" if key == "prompt" else "### " + key))
        if "brief:" + key not in reads:
            add_defect(lib_rel, "READ_FAMILIES holds the brief key `%s`, which no role file gov ships names in its "
                       "`reads`, so it reaches no role" % key)
    for head, reason in unhanded.items():
        if head.lower() == "prompt":
            add_defect(lib_rel, "UNHANDED_BRIEF_HEADS declares `%s`, and a declaration clears no sub-head of that "
                       "name, since `prompt` is read from `## The prompt`: remove this declaration" % head)
        elif head.lower() in keys:
            add_defect(lib_rel, "UNHANDED_BRIEF_HEADS declares `%s`, which READ_FAMILIES holds as a brief key, so "
                       "roles are handed it" % head)
        elif head.lower() not in written:
            add_defect(lib_rel, "UNHANDED_BRIEF_HEADS declares `%s`, and the skeleton %s prints has no such sub-head"
                       % (head, checker_rel))
        if not reason.strip():
            add_defect(lib_rel, "UNHANDED_BRIEF_HEADS declares `%s` with no reason" % head)
    return defects, [], "R18 %d sub-head(s), %d key(s), %d declared" % (len(heads), len(keys), len(unhanded))


def check_closing_command(kit_dir, roles):
    """`([(path, what)], graded)`, R19's defects over `roles`, `{slot: {path, keys, body}}`, the role files the kit at
    `kit_dir` ships, and how many it graded: each one whose `writes` is `product` names CLOSING_COMMAND in its body, and
    that file exists."""
    named, bad = "%s/%s" % (lib.KIT_DIR_TOKEN, CLOSING_COMMAND), []
    graded = [r for r in roles.values() if r["keys"].get("writes") == "product"]
    for r in graded:
        if named not in r["body"]:
            bad.append((r["path"], "writes product and its body does not name %s, the command that closes its pass" % named))
        elif not (pathlib.Path(kit_dir) / CLOSING_COMMAND).is_file():
            bad.append((r["path"], "names %s, and the kit holds no %s" % (named, CLOSING_COMMAND)))
    return bad, len(graded)


def write_legacy_rows(root, kit_dir, out):
    """`--legacy-rows --out <path>` (TOOL-dBoundRoles-17 S6): every path R16 would refuse with no legacy
    home, one per line, sorted, under one `#` header naming the full sha of the commit HEAD names, read by
    `git -C <root> rev-parse --verify --quiet HEAD^{commit}`, written to `out` relative to the working
    directory; exit 0. Where git prints no commit, exit 2 naming git's line and writing nothing; with no
    MEMORY_ROOT, exit 2. The seed argv carries no sha, so this reads the head itself."""
    root = pathlib.Path(root)
    memory_root = lib.read_conf_key(root / ".memory-tree.conf", "MEMORY_ROOT")
    if not memory_root:
        print("roles: R0 — %s declares no MEMORY_ROOT key, or a blank one, so no work order is found"
              % (root / ".memory-tree.conf").as_posix(), file=sys.stderr)
        return 2
    text, why = lib.run_slot_reader(["rev-parse", "--verify", "--quiet", "HEAD^{commit}"], root, lib.CODE_BOUND_S, program="git")
    sha = text.strip()
    if why or not re.fullmatch(r"[0-9a-f]{40}", sha):
        print("roles: --legacy-rows — HEAD names no commit, so no seed sha is stamped and nothing is written: git %s"
              % (why or "printed %r, no sha" % sha[:80]), file=sys.stderr)
        return 2
    slots = sorted(p.name[:-len(".agent.md")] for p in (pathlib.Path(kit_dir) / "agents").glob("*.agent.md"))
    found, _counts = lib.scan_work_orders(root, memory_root, slots)
    paths = sorted({rel for rel, _what in found})
    text = ("# work-order legacy population — seeded once by test.seed at %s; never re-seeded over\n" % sha
            + "".join(p + "\n" for p in paths))
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


def print_tag_rows(mode, text):
    """`--print-tag-rows role|stage` (TOOL-dBoundRoles-14 S2, S3): one JSON object per member,
    `{"tag", "line", "text"}`, of the text handed on stdin and of nothing else, so the tag index's rows
    stay keyed by committed blob. `role`: a role file's `role.<name>` at its `name:` line, its text the
    raw `rules` value, through `parse_front_matter`. `stage`: each distinct stage key of every
    `[[workflow]]` entry's stage rows, through `derive_stage_map`, `derive_stage_field_tag`'s fold at the
    first `key =` line of a `[[workflow.stages]]` row carrying it (TOOL-dBoundRoles-22 S2), its text the
    key. The rows are not validated: a malformed name is the shape check's to red.
    A text that does not parse prints the defect on stderr, exit 2."""
    text = text.replace("\r\n", "\n")
    rows = []
    if mode == "role":
        try:
            keys, _body = lib.parse_front_matter("<stdin>", text)
        except lib.RolesError as e:
            print("roles: %s" % e, file=sys.stderr)
            return 2
        if keys.get("name"):
            n = next((i for i, ln in enumerate(text.split("\n"), 1) if ln.startswith("name:")), 1)
            rows.append({"tag": "role." + keys["name"], "line": n, "text": keys.get("rules", "")})
    else:
        try:
            entries = tomllib.loads(text).get("workflow") or []
        except tomllib.TOMLDecodeError as e:
            print("roles: <stdin>: R6 — not valid TOML — %s" % e, file=sys.stderr)
            return 2
        # the line of each row's `key =`, read inside a `[[workflow.stages]]` table only, first one wins
        at, table = {}, None
        for i, ln in enumerate(text.split("\n"), 1):
            head = re.match(r"\s*\[\[?\s*([^\]]*?)\s*\]\]?", ln)
            if head:
                table = head.group(1)
                continue
            m = re.match(r"""\s*key\s*=\s*(["'])(.*?)\1""", ln)
            if table == "workflow.stages" and m:
                at.setdefault(m.group(2), i)
        seen = set()
        for entry in entries if isinstance(entries, list) else ():
            for key in lib.derive_stage_map(entry):
                tag = lib.derive_stage_field_tag(key)
                if tag in seen:
                    continue
                seen.add(tag)
                rows.append({"tag": tag, "line": at.get(key, 1), "text": key})
    for row in rows:
        print(json.dumps(row, ensure_ascii=False))
    return 0


def print_rows(mode, text):
    """`--print-rows role|workflow` (TOOL-dBoundRoles-81 S1): the rows of the text handed on stdin, as the
    playbook kit's overlay composition reads gov's rows of the kind, one JSON object per row, graded
    nothing. `role`: the text is one role file, through `parse_front_matter`; one object, `tag`
    `role.<name>` and every front-matter key, each value folded by its `role-schema.toml` shape: a
    `list` its comma-separated entries, an `entries` its `;`-separated ones, each stripped and the empty
    ones dropped, a `class` a list of its one class, any other shape the raw string. `workflow`: the text
    is a `workflows.toml`; one object per `[[workflow]]` entry, `tag` `workflow.<name>` and every key of
    the entry as TOML reads it. A text that does not parse, a role naming no `name`, and an entry typing
    `tag` or naming no `name` print the defect on stderr, exit 2."""
    text = text.replace("\r\n", "\n")
    rows = []
    if mode == "role":
        try:
            keys, _body = lib.parse_front_matter("<stdin>", text)
        except lib.RolesError as e:
            print("roles: %s" % e, file=sys.stderr)
            return 2
        if not keys.get("name"):
            print("roles: <stdin>: R2 — the front matter names no `name`, so the row has no tag", file=sys.stderr)
            return 2
        shapes = {r["key"]: r["shape"] for r in lib.load_role_schema()}
        row = {"tag": "role." + keys["name"]}
        for key, value in keys.items():
            shape = shapes.get(key)
            if shape in ("list", "entries"):
                value = [v.strip() for v in value.split("," if shape == "list" else ";") if v.strip()]
            elif shape == "class":
                value = [value] if value else []
            row[key] = value
        rows.append(row)
    else:
        try:
            entries = tomllib.loads(text).get("workflow") or []
        except tomllib.TOMLDecodeError as e:
            print("roles: <stdin>: R6 — not valid TOML — %s" % e, file=sys.stderr)
            return 2
        for i, entry in enumerate(entries if isinstance(entries, list) else [entries], 1):
            name = entry.get("name") if isinstance(entry, dict) else None
            if not isinstance(name, str) or not name:
                print("roles: <stdin>: R6 — [[workflow]] entry %d names no `name`, so the row has no tag" % i,
                      file=sys.stderr)
                return 2
            if "tag" in entry:
                print("roles: <stdin>: R6 — [[workflow]] entry %s types `tag`, which --print-rows derives from "
                      "its name" % name, file=sys.stderr)
                return 2
            rows.append({"tag": "workflow." + name, **entry})
    for row in rows:
        print(json.dumps(row, ensure_ascii=False, default=str))
    return 0


def read_json_file(path):
    """The JSON value of the file at `path`, read as UTF-8; RolesError naming the path where it does not read."""
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as e:
        raise lib.RolesError("%s does not read as JSON: %s" % (path, e))


def check_actor_patch_file(root, kit_dir, path):
    """`--check-actor-patch <file>` (TOOL-dBoundRoles-20 S6): `<file>` holds `{"item": <the composed item
    row>, "original": <gov's actor, role:<slot>>}`, the one row the loop kit's item check hands; the item's
    `actor` names the repository role, read from `roles_lib.build_roles` at HEAD, and the original role is
    gov's own file. One `roles: actor patch · ...` line per refusal of `roles_lib.check_actor_patch`, exit 1;
    exit 0 admitted; 2 where the file does not read or names no role the composition holds."""
    try:
        data = read_json_file(path)
        item, original = data.get("item") or {}, str(data.get("original") or "")
        roles, _notes, refused = lib.build_roles(root, "HEAD", kit_dir)
        workflows, _wnotes, wrefused = lib.build_workflows(root, "HEAD", kit_dir)
    except (lib.RolesError, AttributeError) as e:
        print("roles: --check-actor-patch — %s" % e, file=sys.stderr)
        return 2
    for line in refused + wrefused:
        print("roles: actor patch · the composition is refused: %s" % line)
    if refused or wrefused:
        return 1
    actor = str(item.get("actor") or "")
    slot = lib.derive_repository_slot("role." + actor.partition(":")[2])
    gov = lib.load_roles(kit_dir).get(original.partition(":")[2] or original)
    role = roles.get(slot)
    if role is None or gov is None or not actor.startswith("role:"):
        print("roles: --check-actor-patch — item %s names %r and gov's row %r, and the composition holds no role "
              "for %s" % (item.get("tag"), actor, original, actor if role is None else original), file=sys.stderr)
        return 2
    refusals = lib.check_actor_patch(item, role, dict(gov, tag="role." + gov["keys"].get("name", "")), workflows)
    for line in refusals:
        print("roles: actor patch · item %s · %s" % (item.get("tag"), line))
    return 1 if refusals else 0


def print_scenario_rows(root, kit_dir, path):
    """`--scenario-rows <file>` (TOOL-dBoundRoles-20 S11): `<file>` holds the activated rows of a build's
    placed scenarios, `{kind tag: [row]}` as the loop kit's `scenario.read_activated_rows` returns them; the
    check runs over the composition with the `kind.role` and `kind.workflow` rows handed after the overlay's,
    and prints its lines, then one `roles: composed <tag> · origin: <origin>` line per composed role and
    entry. -> the check's exit."""
    try:
        rows = read_json_file(path)
        if not isinstance(rows, dict) or not all(isinstance(v, list) for v in rows.values()):
            raise lib.RolesError("%s holds no {kind tag: [row]} object" % path)
        composed = {}
        defects, notes, summary = check_roles(root, kit_dir, False, rows, composed)
    except lib.RolesError as e:
        print("roles: %s" % e)
        return 2
    for line in defects + notes:
        print(line)
    print(summary)
    for slot, r in (composed.get("roles") or {}).items():
        print("roles: composed %s · origin: %s" % (r.get("tag", "role." + slot), r.get("origin", "gov")))
    for w in composed.get("workflows") or ():
        print("roles: composed %s · origin: %s" % (w.get("tag", "workflow.%s" % w.get("name")), w.get("origin", "gov")))
    return 1 if defects else 0


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args, root, write, legacy, out, mode = list(argv), None, False, False, None, None
    if args[:1] == ["--print-tag-rows"] and args[1:] in (["role"], ["stage"]):
        return print_tag_rows(args[1], sys.stdin.buffer.read().decode("utf-8", "replace"))
    if args[:1] == ["--print-rows"] and args[1:] in (["role"], ["workflow"]):
        return print_rows(args[1], sys.stdin.buffer.read().decode("utf-8", "replace"))
    usage = ("usage: python check_roles.py [--root <dir>] [--write] | [--root <dir>] --legacy-rows --out <path> "
             "| --print-tag-rows role|stage | --print-rows role|workflow "
             "| [--root <dir>] --check-actor-patch <file> | [--root <dir>] --scenario-rows <file>")
    while args:
        a = args.pop(0)
        if a == "--write":
            write = True
        elif a == "--legacy-rows":
            legacy = True
        elif a == "--root" and args:
            root = args.pop(0)
        elif a == "--out" and args and out is None:
            out = args.pop(0)
        elif a in ("--check-actor-patch", "--scenario-rows") and args and mode is None:
            mode = (a, args.pop(0))
        else:
            print(usage, file=sys.stderr)
            return 2
    if legacy != (out is not None) or (legacy and write) or (mode is not None and (legacy or write)):
        print(usage, file=sys.stderr)
        return 2
    if root is None:
        text, why = lib.run_slot_reader(["rev-parse", "--show-toplevel"], ".", lib.CODE_BOUND_S, program="git")
        if why or not text.strip():
            print("roles: R0 — git names no repository at the working directory; pass --root: %s"
                  % (why or "it printed nothing"), file=sys.stderr)
            return 2
        root = text.strip()
    if legacy:
        return write_legacy_rows(root, KIT_DIR, out)
    if mode is not None:
        return (check_actor_patch_file if mode[0] == "--check-actor-patch" else print_scenario_rows)(
            root, KIT_DIR, mode[1])
    try:
        defects, notes, summary = check_roles(root, KIT_DIR, write)
    except lib.RolesError as e:
        print("roles: %s" % e)
        return 2
    for line in defects + notes:
        print(line)
    print(summary)
    return 1 if defects else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
