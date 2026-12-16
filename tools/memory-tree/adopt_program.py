#!/usr/bin/env python3
"""adopt_program.py — the adopt program the core's own command runs where distribution is absent
(TOOL-dLinkedLibrary-8): a census of an adopter's own practices, the owner's ruling on each, the decisions its
documents hold, rated by two raters, and the reconstruction of the code no dossier claims.

    python <prefix>/memory-tree/adopt_program.py census --build <slug> --unit <id>
    python <prefix>/memory-tree/adopt_program.py practices --build <slug> --unit <id> [--rule <census record> <ruling> --reason <text>]
    python <prefix>/memory-tree/adopt_program.py decisions --build <slug> --unit <id> --candidates
    python <prefix>/memory-tree/adopt_program.py decisions --build <slug> --unit <id> --rate <labels-a> <labels-b>
    python <prefix>/memory-tree/adopt_program.py decisions --build <slug> --unit <id> --ratify [<candidate id> ratified|declined --reason <text>]
    python <prefix>/memory-tree/adopt_program.py reconstruct --build <slug> --unit <id> [--land <dossier> --reconstructed-from <sha> --source <path>...]
    python <prefix>/memory-tree/adopt_program.py --fixture --plant <case>
    python <prefix>/memory-tree/adopt_program.py --selftest

Its caller is `core.py adopt <verb>`, which tests the owner proof once before it dispatches a `--rule` or a
`--ratify` naming a candidate; a direct run skips that proof, and the lease refusal below alone holds it. Every
record is minted under `--build` and `--unit`, the build the owner opened for the adoption and its unit, through
the record door `build_records.write_new_record`, which derives each record's origin.

THE CENSUS. `scan_practices(root, sha)` reads the tree at `sha` and never runs anything in it, over the classes
of `CLASSES`: `lint-config`, one practice per tool; `ci-job`, each job of a `CI_WORKFLOWS` file, both GitHub
globs `.github/workflows/*.yml` and `.github/workflows/*.yaml` among them, its own practice, read by indentation,
`refused: <pattern>` where a line of the job, git's `-c <value>` and `--<name>=<value>` options and a leading
`npx`, `pnpm dlx` or `yarn dlx` folded first, matches `CI_REFUSE_PATTERNS`, and in a GitHub workflow else
`refused: write-all` or `refused: <scope>: write` for a job-level or workflow-level `permissions:` write grant,
else `refused: secrets.<name>` for a secret the job reads other than `secrets.GITHUB_TOKEN`, as `secrets.<name>`,
`secrets['<name>']` or `secrets["<name>"]`, else `refused: secrets inherit` for a job key `secrets: inherit`,
else `refused: no permissions block — default token grant unknown` where neither the job nor its workflow
carries a `permissions:` key, and in a GitLab or
Azure job else `refused: opaque step <key> <value>` for a line keyed `trigger:`, `include:`, `extends:` or `<<:`
(GitLab), `task:` or `template:` (Azure), or, in GitLab, whose value is a `!reference` tag or an alias, read as
`refused: opaque step !reference <value>` and `refused: opaque step alias *<name>`, every job of a GitLab file
with a top-level `include:` reading `refused: opaque step include <value>`, since the census holds none of that
text; a `!reference`, alias or merge key under `default:` refuses every job in the file, each reading
`refused: opaque step <key> default:<child>`, and one in any other top-level block reaching every job,
`variables:`, `workflow:`, `image:`, `services:`, `cache:`, `before_script:` or `after_script:`, each reading
`refused: opaque step <key> <block>:<child>`; a GitLab `spec:` header document before the first `---` is never a
job, and a `$[[` interpolation refuses the job whose lines hold it, and every job when it sits outside a job,
`refused: opaque step inputs <name>`; an Azure stage template or job template, a `- template:` item under `stages:` or `jobs:`, a census row of
its own reading `refused: opaque step template <value>`, and every row of an Azure file holding a top-level
`extends:` template reading `refused: opaque step extends <value>`, else `refused: unreadable credentials <name>`
for a `$name`, `${name}`, `$(name)`,
`$env:name` or `%name%` reference whose name holds `token`, `secret`, `password`, `passwd`, `key`, `credential`
or `auth`, else, in a GitLab job, `refused: unreadable credentials <key>` for a line keyed `secrets:` or
`id_tokens:`, a GitLab job read with the lines of `default:`'s `before_script`, `script` and `after_script`, and of
a top-level `before_script:` and `after_script:`, which run in every job; `decision-doc`, one
practice per `adr` or `decisions` directory and per tracked `DECISIONS.md`; `codeowners`; `comment-convention`,
one practice per marker, counted by `git grep -c`; and `instruction-file`. The memory root and the kits' own tool
root are outside every class. `census` writes one `census` record per practice caused by the unit, ranked by
`derive_practice_rank`, instances first; a re-run at the same sha answers `exists` for each.

THE PRACTICES. `practices` lists each practice no `ruling` names, in rank order, with the recommendation and the
reading `retrofit.practice-pending` gives; `--rule` writes one `ruling` caused by the census record, refusing a
second ruling of one practice, an `import` of a `refused` job, and a mint under the build lease.

THE DECISIONS. `--candidates` prints `<id>\\t<text>` per candidate: each `##` section of a decision document,
or its H1 where it has none, and under `docs-and-trailers` each `Decided` trailer at HEAD; the id is the first
eight hex of the SHA-1 of `<source>#<anchor>`, and a candidate a `declined` ruling names is never listed again.
`--rate` reads two labels files through `decision_rubric.read_label_rows` and computes `derive_kappa`: below
`PASS_KAPPA` nothing moves, one `re-dispatch` is drawn on the build's budget and `budget.py count` read, exit 3
naming the agreement, or the exhausted bound where `count` prints `non-converging` or the draw `exhausted`. At or
above it the routing record is written, one row per candidate, `decision_rubric.derive_settled_rows` settling
each under `split_major=False`: the raters' agreed class, or `split`, never major. `--ratify` lists, under `docs-owner-ratifies` and
`docs-and-trailers`, each candidate settled `major` or `split` no ruling names, and writes the owner's
`ratified` or `declined` ruling; `read_decision_lifecycle` derives `rejected` from a `declined` ruling and never
rewrites the record.

THE RECONSTRUCTION. Under `retrofit.reconstruct = "on-touch"`, the default, `reconstruct` runs nothing. Under
`at-adoption` it runs once after a census, and under `on-ask` each time: where the codebase map is installed it
writes a `research` record `<date>-build-<unit>-reconstruct-brief.md` caused by the newest census record, naming
each code path no dossier names, per top-level directory. `--land` lands one returned dossier under the map's
`features/` with its `**Origin:** reconstructed@<sha8> <sources>` line under its H1, refusing a name that exists.

Each `retrofit.*` key is read once per verb through `tree_lib.read_policy_value`; where no policy kit resolves
the verb takes the catalogue default and says so on stderr. Exit 0 done, 2 a refusal, 3 an agreement below the
floor, 4 a mint waiting offline. WHAT IT DOES NOT CHECK: a practice class `CLASSES` does not name; whether a
section headed in a decision document is a decision, which the raters answer; whether a dossier naming a path
describes it.
"""
from __future__ import annotations

import argparse
import datetime
import fnmatch
import hashlib
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import tomllib

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import build_records  # noqa: E402  the record door every record goes through
import decision_rubric  # noqa: E402  the labels reader, the agreement and its floor (TOOL-dLinkedLibrary-1)

SAY = "adopt"
VERBS = ("census", "practices", "decisions", "reconstruct")
CLASSES = ("lint-config", "ci-job", "decision-doc", "codeowners", "comment-convention", "instruction-file")
#: a CI job one of whose lines holds one of these deploys, publishes or pushes, and is refused at the census
CI_REFUSE_PATTERNS = ("git push", "npm publish", "twine upload", "docker push", "gh release", "deploy",
                      "yarn publish", "cargo publish", "gem push", "poetry publish", "gradle publish", "helm push",
                      "terraform apply", "pulumi up", "kubectl apply", "aws s3 cp", "aws s3 sync")
LINT_FILES = ((".eslintrc*", "eslint"), (".prettierrc*", "prettier"), (".editorconfig", "editorconfig"),
              (".flake8", "flake8"), (".pylintrc", "pylint"), (".shellcheckrc", "shellcheck"),
              (".golangci.yml", "golangci-lint"))
PYPROJECT_LINTERS = ("ruff", "black", "isort", "flake8", "pylint", "mypy", "pyright", "pydocstyle", "bandit")
CI_WORKFLOWS = (".github/workflows/*.yml", ".github/workflows/*.yaml", ".gitlab-ci.yml", "azure-pipelines.yml")
#: the GitLab top-level blocks that reach every job, none a job of its own (TOOL-dLinkedLibrary-84 S1), `spec` a
#: header with no `---` after it (TOOL-dLinkedLibrary-89 S1)
GITLAB_JOB_WIDE_KEYS = ("default", "variables", "workflow", "image", "services", "cache", "before_script",
                        "after_script", "spec")
GITLAB_KEYS = ("stages", "include") + GITLAB_JOB_WIDE_KEYS
#: the children of a GitLab `default:` whose lines join every job (TOOL-dLinkedLibrary-63 S1)
GITLAB_DEFAULT_KEYS = ("before_script", "script", "after_script")
#: a GitLab or Azure job's keys that run text the census does not hold, so the job is refused (TOOL-dLinkedLibrary-63 S2);
#: GitLab's `extends` and the merge key `<<` take a job's text from elsewhere (TOOL-dLinkedLibrary-71 S1)
CI_OPAQUE_KEYS = {"gitlab": ("trigger", "include", "extends", "<<"), "azure": ("task", "template")}
#: a GitLab or Azure job referencing a variable whose name holds one of these is refused (TOOL-dLinkedLibrary-63 S3)
CI_CREDENTIAL_WORDS = ("token", "secret", "password", "passwd", "key", "credential", "auth")
#: a variable reference, `$env:name` tried before a bare `$name`
CI_VARIABLE_RE = re.compile(r"\$env:([\w.]+)|\$\{([\w.]+)\}|\$\(([\w.]+)\)|%([\w.]+)%|\$([\w.]+)")
DECISION_DIRS = ("adr", "decisions")
CODEOWNERS = ("CODEOWNERS", ".github/CODEOWNERS", "docs/CODEOWNERS")
MARKERS = ("TODO(", "FIXME", "XXX")
INSTRUCTION_FILES = ("CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md", ".cursorrules")
PATHS_SHOWN = 5
PRACTICE_RULINGS = ("import", "translate", "alongside", "retire")
CANDIDATE_RULINGS = ("ratified", "declined")
#: `retrofit.practice-pending` -> (the recommended ruling, how an unruled practice reads)
PENDING = {"alongside": ("alongside", "alongside, kept as it is"),
           "propose-retire": ("retire", "retire proposed, kept as it is until the owner rules")}
ID_HEX = 8
ROUTING = "decision-routing"
BRIEF = "reconstruct-brief"
ITEM_DECISIONS = "item.adopt.decisions"
CODE_SUFFIXES = (".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".sh", ".go", ".rs", ".java", ".kt", ".rb",
                 ".c", ".h", ".cc", ".cpp", ".cs", ".swift", ".php")
ROW_RE = re.compile(r"^\| `(?P<id>[0-9a-f]{8})` \| (?P<source>\S+) \| (?P<a>[a-z-]+) \| (?P<b>[a-z-]+) \| "
                    r"(?P<settled>[a-z-]+) \| (?P<major>yes|no) \| (?P<origin>[^|]+) \| (?P<lifecycle>[a-z]+) \|$")


# ------------------------------------------------------------------------------------------ reads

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

def run_git(root, *args) -> str:
    """`git <args>` at `root`, its stdout as UTF-8; an empty string where git refuses."""
    p = subprocess.run(["git", *args], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                       errors="replace", stdin=subprocess.DEVNULL)
    return p.stdout if p.returncode == 0 else ""


def read_blob(root, sha, path) -> str:
    """The text of `path` at `sha`, empty where it is no file there."""
    return run_git(root, "show", f"{sha}:{path}")


def read_memory_root(root) -> str:
    """The memory root the conf names, `memory` by default."""
    return (build_records.read_design_conf(root).get("MEMORY_ROOT") or "memory").strip().strip("/")


def derive_tool_root() -> str | None:
    """The directory the kits are installed under, repository-relative, from this kit's place in its own checkout;
    None where the kit sits at no prefix."""
    import record_kinds  # noqa: E402  the kit's derived place in its checkout
    parent = pathlib.PurePosixPath(record_kinds.derive_kit_rel()).parent.as_posix()
    return None if parent in (".", "") else parent


def read_map_root(root) -> str | None:
    """The codebase map's root where the map is installed, its `.codebase-map.conf` at the root naming
    `MAP_ROOT`, `memory/map` by default; None where the conf is absent."""
    conf = pathlib.Path(root, ".codebase-map.conf")
    if not conf.is_file():
        return None
    value = "memory/map"
    for line in conf.read_text(encoding="utf-8").splitlines():
        key, eq, rest = line.strip().partition("=")
        if eq and key.strip() == "MAP_ROOT" and rest.strip():
            value = rest.strip().strip("'\"")
    return value.strip("/")


def read_key(read, key, default):
    """`read()`, one `retrofit.*` key's value; its catalogue `default` where no policy kit resolves, said on
    stderr. ValueError from the reader passes: the verb's refusal."""
    try:
        return read()
    except LookupError as exc:
        print(f"{SAY}: {key} reads its catalogue default {default}: no policy kit resolves: {exc}", file=sys.stderr)
        return default


def derive_ci_line(ln) -> str:
    """One lowercased job line folded before `CI_REFUSE_PATTERNS` is matched (TOOL-dLinkedLibrary-51 S3): after
    `git`, each `-c <value>` and `--<name>=<value>` token skipped, so `git -c <dir> push` reads `git push`; a
    leading `npx`, `pnpm dlx` or `yarn dlx` stripped. A spaced long flag, `--git-dir <d>`, is not folded."""
    ln = re.sub(r"(?<![\w.-])git(?:\s+(?:-c\s+\S+|--[\w-]+=\S+))+(?=\s|$)", "git", ln)
    return re.sub(r"(?<![\w.-])(?:npx|pnpm\s+dlx|yarn\s+dlx)\s+", "", ln)


def read_ci_interpolation(lines) -> str | None:
    """`opaque step inputs <name>` of the first line holding a GitLab `$[[` interpolation, whose value the
    pipeline's `spec:` header or its caller supplies: `<name>` the text after `inputs.` up to whitespace, `|` or
    `]]`, else the trimmed text between `$[[` and `]]`, to the line's end where none closes it; None where no line
    holds one (TOOL-dLinkedLibrary-89 S2)."""
    for ln in lines:
        if (at := ln.find("$[[")) >= 0:
            rest = ln[at + 3:].lstrip()
            name = (re.match(r"(?:(?!\]\])[^\s|])*", rest[len("inputs."):]).group(0) if rest.startswith("inputs.")
                    else rest.split("]]", 1)[0].strip())
            return f"opaque step inputs {name}"
    return None


def derive_ci_file_refusal(jobs, reason) -> list:
    """`[(job, reason)]`, every job of one CI file paired with one file-wide `reason`: the one function each
    file-wide refusal calls (TOOL-dLinkedLibrary-71 S2)."""
    return [(job, reason) for job in jobs]


def read_ci_grant(block) -> str | None:
    """The write grant the `permissions:` key of `block`, lowercased lines, holds: `write-all`, else the first
    `<scope>: write` under it; None where it grants neither (TOOL-dLinkedLibrary-51 S5)."""
    for n, ln in enumerate(block):
        if not (m := re.match(r"^(\s*)permissions:\s*(\S*)", ln)):
            continue
        if m.group(2) == "write-all":
            return "write-all"
        for sub in block[n + 1:]:
            if sub.strip() and len(sub) - len(sub.lstrip(" ")) <= len(m.group(1)):
                break
            if s := re.match(r"^\s*([\w-]+):\s*write\s*(?:#.*)?$", sub):
                return f"{s.group(1)}: write"
    return None


def read_ci_jobs(text, path) -> list:
    """`[(job, refusing reason or None)]` of one CI file, read by indentation without a YAML library: a GitHub
    workflow's `jobs:` children, a GitLab file's top-level keys but its reserved ones and `.hidden` ones, and an
    Azure file's `- job:` and `- deployment:` entries. A job's block is its head and every line under it
    indented past it, a GitLab job's joined by the lines of `default:`'s `GITLAB_DEFAULT_KEYS` children, each
    line folded by `derive_ci_line`; the reason is the first `CI_REFUSE_PATTERNS` entry a line holds, else, in a
    GitHub workflow, the job's or its workflow's write grant by `read_ci_grant`, else the first `secrets.<name>`,
    `secrets['<name>']` or `secrets["<name>"]` the job reads other than `secrets.github_token`, read as
    `secrets.<name>` (TOOL-dLinkedLibrary-51), else a job key `secrets: inherit`, `secrets inherit`, else, where
    neither the job nor its workflow carries a `permissions:` key, `no permissions block — default token grant
    unknown` (TOOL-dLinkedLibrary-64 S9); else, in a GitLab or Azure job, the
    first line keyed by a `CI_OPAQUE_KEYS` key, `opaque step <key> <value>`, or, in a GitLab job, whose value
    opens with a `!reference` tag, `opaque step !reference <value>`, or is an alias, `opaque step alias *<name>`,
    else the first variable reference whose name holds a `CI_CREDENTIAL_WORDS` word, `unreadable credentials
    <name>` (TOOL-dLinkedLibrary-63, TOOL-dLinkedLibrary-71 S1), else, in a GitLab job, the first line keyed
    `secrets:` or `id_tokens:`, `unreadable credentials <key>` (TOOL-dLinkedLibrary-74 S18). A GitLab file with a top-level `include:` gives
    every job `opaque step include <value>` through `derive_ci_file_refusal` (TOOL-dLinkedLibrary-71 S2).
    A `!reference`, alias or merge key under `default:` refuses every job in the file.
    The nested `read_opaque_step` runs over every line below `default:`, and its first hit gives every job
    `opaque step <key> default:<child>`, `<child>` the innermost key holding it on the hit's line or above it
    (TOOL-dLinkedLibrary-76, TOOL-dLinkedLibrary-91 S6). The
    nested `read_flow_step` reads the `default:` line's own value, a flow collection to its closing bracket, and
    each line's whole value below it, for a `!reference`, alias or merge key at a node's start; on the line's own
    value `<child>` is the nearest key before the token at its flow depth (TOOL-dLinkedLibrary-83), else at the
    nearest enclosing depth holding one, so a token in a flow sequence or a keyless nested flow mapping names the key
    holding the collection, and empty where no depth holds one, as where the token is the whole value
    (TOOL-dLinkedLibrary-95 S1). The same test runs over every block of `GITLAB_JOB_WIDE_KEYS`, the
    top-level blocks reaching every job, each reading `opaque step <key> <block>:<child>`, and a top-level
    `before_script:` or `after_script:` joins every job as `default:`'s does (TOOL-dLinkedLibrary-84). An Azure
    stage template or job template, a `- template: <value>` item whose parent key is `stages:` or `jobs:`, is a row
    of its own, `template <value>`, always `opaque step template <value>`; an Azure file with a top-level `extends:`
    template gives every row `opaque step extends <value>` through `derive_ci_file_refusal`, `<value>` its block's
    first `template:` (TOOL-dLinkedLibrary-72). Before any test, the nested `derive_block_lines` folds each `>`
    block's same-indent run into one line and joins each backslash-continued line in a block to the next; an
    inline scalar continued on a deeper line refuses the job, after the patterns, as `unreadable multi-line
    scalar <key>` (TOOL-dLinkedLibrary-78), a comment-only line skipped as a blank one is (TOOL-dLinkedLibrary-86
    S3). A header on a list item opening with a key, `- run: |`, ends its block
    at the key's column, so a sibling key of the step stays outside it (TOOL-dLinkedLibrary-85). A GitLab file
    whose lines before its first column-0 `---` hold a top-level `spec:` has a header document, read as blank lines,
    and a `spec:` with no `---` after it is a block of `GITLAB_JOB_WIDE_KEYS`; a job line holding `$[[` refuses the
    job by `read_ci_interpolation`, after its opaque steps, and one on any line outside every job refuses every job
    as a job-wide block's hit does (TOOL-dLinkedLibrary-89). Last in each job's chain, where its own lines give no
    reason, a credential in a block applied to it refuses the job: in GitHub the first `secrets.<name>` of the
    workflow-level `env:`; in GitLab and Azure `unreadable credentials <name>`, `<name>` an Azure job's own `- group:`
    item, else the first credential of a GitLab top-level `variables:` or an Azure pipeline-level one, or GitLab
    `default:`'s `id_tokens:` or `secrets:` key, else that of the `variables:` of the nearest `- stage:` above an Azure
    job; a credential is a variable whose name, or a reference on its lines, holds a `CI_CREDENTIAL_WORDS` word, or an
    Azure `- group:` item, read `group <name>` (TOOL-dLinkedLibrary-79), or an Azure `- template:` item, read
    `template <path>`, whose values Azure reads from that file (TOOL-dLinkedLibrary-82); a job-level one keeps the
    job's own-line reason, `opaque step template <path>`. An Azure `variables:` block, at each of
    those levels and a job's own, is read as a closed set of item forms: a list item `- name:`, `- group:` or
    `- template:`, or a plain mapping key; any other item, a mapping key opening `${{`, or a scalar on the key's line
    refuses the jobs the block applies to, in the credential's slot and scope, as `unreadable variables item <form>`,
    `<form>` `expression` for `${{` or a scalar and the item's first key otherwise; within a block the first item in
    file order giving a reason names it (TOOL-dLinkedLibrary-81). A value on the key's line opening `[` or `{`, or an
    item opening one, after a dash or none, reads `<form>` `flow`, and a value or an item line, its comment cut, that
    is `[]` or `{}` declares no variable and refuses nothing (TOOL-dLinkedLibrary-88, TOOL-dLinkedLibrary-94 S2).
    One leading U+FEFF is dropped before the one split, so a BOM-led first line keeps its column-0 key in every
    dialect (TOOL-dLinkedLibrary-90 S1). Before that split the text is scanned for the first U+0085, U+2028 or
    U+2029, which YAML 1.1 reads as a line break and YAML 1.2 does not, and a file holding one refuses every job as
    `unreadable line break U+<hex>` through `derive_ci_file_refusal`, ahead of every other return
    (TOOL-dLinkedLibrary-93 S1, S2), a row `(file)` first, so a break that hides every job head still prints
    one row naming the file (TOOL-dLinkedLibrary-102 S5)."""
    brk = re.search("[\u0085\u2028\u2029]", text)   # S1: the text, since each line's rstrip drops one at its end
    lines =[ln.rstrip() for ln in text.removeprefix("﻿").replace("\r\n", "\n").split("\n")]
    azure = path.endswith("azure-pipelines.yml")

    def read_indent(ln):
        return len(ln) - len(ln.lstrip(" "))

    def read_block(i):
        out = [lines[i].lower()]   # the head too: an Azure `- deployment:` deploys
        bare = re.match(r"^\s*[\w.-]+:\s*(?:#.*)?$", lines[i])   # a bare key, whose value may be a sequence at its own indent
        for ln in lines[i + 1:]:
            if (ln.strip() and not ln.lstrip().startswith("#") and read_indent(ln) <= read_indent(lines[i])
                    and not (bare and read_indent(ln) == read_indent(lines[i]) and re.match(r"^\s*-(?:\s|$)", ln))):
                break
            out.append(ln.lower())
        return out

    def read_parent_key(i, after=-1):   # the key the list item at `i` sits under, below line `after` (TOOL-dLinkedLibrary-72 S1)
        for ln in reversed(lines[after + 1:i]):
            if not ln.strip() or ln.lstrip().startswith("#"):
                continue
            if read_indent(ln) < read_indent(lines[i]) or (read_indent(ln) == read_indent(lines[i])
                                                           and not ln.lstrip().startswith("-")):
                return m.group(1) if (m := re.match(r"^\s*(?:-\s+)?([\w.-]+):", ln)) else None
        return None

    def derive_block_lines(i):   # `read_block(i)` as the commands it runs, and its split scalar's key (TOOL-dLinkedLibrary-78)
        blk, out, split, k = read_block(i), [], None, 0
        while k < len(blk):
            ln, k = blk[k], k + 1
            out.append(ln)
            head = re.match(r"^\s*(?:-\s+)?(?:[\w.-]+:\s+)?(?:[&!]\S*\s+)*([|>])[-+1-9]{0,2}(?:\s+#.*)?$", ln)
            if not head:   # S3: an inline scalar continued on a deeper line that opens no item and no key;
                # a comment-only line is skipped as a blank one is (TOOL-dLinkedLibrary-86 S3)
                nxt = next((n for n in blk[k:] if n.strip() and not n.lstrip().startswith("#")), None)
                m = re.match(r"^\s*(?:-\s+(?:([\w.-]+):\s+)?|([\w.-]+):\s+)(?!#)(\S.*)$", ln)
                if (split is None and m and nxt is not None and read_indent(nxt) > read_indent(ln)
                        and not re.fullmatch(r"(?:[&!]\S*\s*)+", m.group(3))
                        and not re.match(r"^\s*(?:-(?:\s|$)|(?:-\s+)?[\w.-]+:(?:\s|$))", nxt)):
                    split = m.group(1) or m.group(2) or read_parent_key(i + k - 1)
                continue
            # TOOL-dLinkedLibrary-85 S2: a `- <key>:` header's block ends at the key's column, not the dash's
            item = re.match(r"-\s+(?=[\w.-]+:)", ln.lstrip())
            col = read_indent(ln) + (len(item.group(0)) if item else 0)
            end = next((n for n in range(k, len(blk)) if blk[n].strip() and read_indent(blk[n]) <= col), len(blk))
            least = min((read_indent(n) for n in blk[k:end] if n.strip()), default=0)
            body = []
            for n in blk[k:end]:   # S1: a `>` block's run of non-empty lines at its indentation is one line
                if (head.group(1) == ">" and body and n.strip() and body[-1].strip()
                        and read_indent(n) == least == read_indent(body[-1])):
                    body[-1] += " " + n.strip()
                else:
                    body.append(n)
            cmds = []
            for n in body:   # S2: a line ending in an odd count of backslashes joins the block's next line
                if cmds and re.search(r"(?<!\\)(?:\\\\)*\\$", cmds[-1]):
                    cmds[-1] = re.sub(r"\s*\\$", "", cmds[-1]) + " " + n.lstrip()
                else:
                    cmds.append(n)
            out, k = out + cmds, end
        return out, (split.lower() if split else None)

    def read_opaque_step(block):   # the one indirection test: `(key, value)` of the first keyed, tagged or aliased line
        key = rf"^\s*(?:-\s+)?({'|'.join(map(re.escape, opaque))}):(?=\s|$)\s*(.*)$"
        for ln in block:
            if m := re.match(key, ln):
                return m.group(1), m.group(2)
            if tagged and (m := re.match(tagged, ln)):
                if m.group(1):
                    return "!reference", m.group(1).strip()[len("!reference") + 1:]
                return "alias", f"*{m.group(2)}"
        return None

    def read_flow_step(texts):   # `(key, child)` of the first `!reference`, alias or merge key a value holds (TOOL-dLinkedLibrary-83)
        depth, keys, start = 0, {0: ""}, True   # `start`: the next token opens a node, where a tag or an alias can sit
        for text in texts:   # S1: a flow collection is read across lines to its closing bracket, or to the end
            for t in re.findall(r"[\[\]{},]|<<\s*:|[^\s\[\]{},]+:(?=\s|$|[,\]}])|[^\s\[\]{},]+",
                                re.sub(r"(?:^|\s)#.*$", "", text)):
                if t in ("[", "{"):
                    depth, start = depth + 1, True
                    keys[depth] = ""
                elif t in ("]", "}"):
                    depth, start = max(depth - 1, 0), False
                elif t == "," or t == "-":
                    start = True
                elif re.fullmatch(r"<<\s*:", t) or (start and (t == "!reference" or re.fullmatch(r"\*[\w-]+", t))):
                    return (("<<" if t.startswith("<<") else "!reference" if t[0] == "!" else "alias"),
                            next((keys[d] for d in range(depth, -1, -1) if keys[d]), ""))   # TOOL-dLinkedLibrary-95 S1
                elif t.endswith(":"):   # S2: the nearest key before the token at its own flow depth
                    keys[depth], start = t[:-1], True
                else:
                    start = t[0] in "&!"   # an anchor or another tag still opens the node
            if depth == 0:
                return None
        return None

    def read_secret(block):   # the first `secrets.<name>` a block reads, `secrets.github_token` aside (TOOL-dLinkedLibrary-51 S5)
        return next((f"secrets.{m.group(1) or m.group(2)}" for ln in block
                     for m in re.finditer(r"secrets(?:\.([\w-]+)|\[\s*['\"]([\w-]+)['\"]\s*\])", ln)
                     if (m.group(1) or m.group(2)) != "github_token"), None)

    def read_ci_credential(at, names=True):   # the first reason the `variables:` block at line `at` gives (TOOL-dLinkedLibrary-79 S2)
        comment, empty = r"(?:^|\s)#.*$", ("[]", "{}")   # read by the key line and each item line (TOOL-dLinkedLibrary-94 S2)
        value = re.sub(comment, "", lines[at].split(":", 1)[1]).strip() if azure else ""
        if value in empty:   # an empty flow collection declares no variable (TOOL-dLinkedLibrary-88 S4)
            return None
        if value:   # a flow value (TOOL-dLinkedLibrary-88 S1), else a scalar on the key's line (TOOL-dLinkedLibrary-81 S2)
            return f"unreadable variables item {'flow' if value[0] in '[{' else 'expression'}"
        found = []   # [a variable's name, a group's or an unread form's reason, its lines], one per item at the first child indent
        body = [ln for ln in read_block(at)[1:] if ln.strip() and not ln.lstrip().startswith("#")]
        least = min((read_indent(ln) for ln in body), default=0)
        for ln in body:
            if read_indent(ln) > least and found:
                found[-1][2].append(ln)
                continue
            if re.sub(comment, "", ln).strip() in empty:   # a next-line `[]` or `{}` is no item (TOOL-dLinkedLibrary-94 S2)
                continue
            m = (re.match(r"^\s*-\s+(name|group):\s*['\"]?([^'\"\s#]+)", ln)
                 or azure and re.match(r"^\s*-\s+(template):(?=\s|$)\s*['\"]?([^'\"\s#]*)", ln)   # TOOL-dLinkedLibrary-82 S1
                 or re.match(r"^\s*()([\w.-]+):(?=\s|$)", ln))
            if m:   # a group's or a template's values live outside the file, a credential whatever its name
                found.append([None, f"unreadable credentials {m.group(1)} {m.group(2)}".rstrip(), [ln]]
                             if m.group(1) in ("group", "template") else [m.group(2), None, [ln]])
            else:   # TOOL-dLinkedLibrary-81 S1, S2: an Azure item outside the closed set, its form `expression`, `flow`
                form = ("expression" if re.match(r"^\s*(?:-\s*)?\$\{\{", ln)   # (TOOL-dLinkedLibrary-88 S2) or its first key
                        else "flow" if re.match(r"^\s*(?:-\s*)?[\[{]", ln) else re.match(r"^\s*(?:-\s*)?([^:]*)", ln).group(1))
                found.append([None, f"unreadable variables item {form.strip()}".rstrip() if azure else None, [ln]])
        for name, said, text in found:   # the first item in file order whose read gives a reason (TOOL-dLinkedLibrary-81 F2)
            refs = (next(g for g in m.groups() if g) for ln in text for m in CI_VARIABLE_RE.finditer(ln))
            if said or (names and name and any(w in n for n in [name, *refs] for w in CI_CREDENTIAL_WORDS)):
                return said or f"unreadable credentials {name}"
        return None

    heads, github, opaque, joined, tagged, include, extends, templates = [], False, (), [], None, None, None, {}
    applied, stages = None, {}   # a file-level block's credential, each Azure stage's (TOOL-dLinkedLibrary-79 S1)
    inherited = None   # a job-wide block's hit, file-wide (TOOL-dLinkedLibrary-76 S2, TOOL-dLinkedLibrary-84 S2)
    joined_split = None   # the split scalar's key in a `joined` child (TOOL-dLinkedLibrary-78 S3)
    if azure:
        opaque = CI_OPAQUE_KEYS["azure"]
        heads = [(i, m.group(2)) for i, ln in enumerate(lines)
                 if (m := re.match(r"^\s*- (job|deployment):\s*['\"]?([\w.-]+)", ln))]
        templates = {i: m.group(1).strip() for i, ln in enumerate(lines)   # a stage or job template, a row of its own
                     if (m := re.match(r"^\s*- template:(?=\s|$)(.*)$", ln))
                     and read_parent_key(i) in ("stages", "jobs")}
        heads = sorted(heads + [(i, f"template {v}".rstrip()) for i, v in templates.items()])
        at = next((i for i, ln in enumerate(lines) if re.match(r"^extends:(?=\s|$)", ln)), None)
        if at is not None:
            extends = next((m.group(1).strip() for ln in read_block(at)[1:]
                            if (m := re.match(r"^\s*template:(?=\s|$)(.*)$", ln))), "")
        at = next((i for i, ln in enumerate(lines) if re.match(r"^variables:(?=\s|$)", ln)), None)
        applied = read_ci_credential(at) if at is not None else None   # the pipeline level
        for i, ln in enumerate(lines):   # each stage's own `variables:`, at the stage item's key column
            if m := re.match(r"^(\s*-\s+)stage:", ln):
                own = " " * len(m.group(1)) + "variables:"
                at = next((n for n in range(i + 1, i + len(read_block(i)))
                           if re.match(rf"^{own}(?=\s|$)", lines[n])), None)
                stages[i] = read_ci_credential(at) if at is not None else None
    elif path.endswith(".gitlab-ci.yml"):
        opaque = CI_OPAQUE_KEYS["gitlab"]
        sep = next((i for i, ln in enumerate(lines) if re.match(r"^---(?=\s|$)", ln)), None)
        if sep is not None and any(re.match(r"^spec:(?=\s|$)", ln) for ln in lines[:sep]):
            lines[:sep + 1] = [""] * (sep + 1)   # the header document, never a job (TOOL-dLinkedLibrary-89 S1)
        tagged =r"^\s*(?:-\s+)?(?:[\w.-]+:\s+)?(?:(!reference(?:\s.*)?)|\*([\w-]+))\s*$"
        include = next((m.group(1).lower().strip() for ln in lines if (m := re.match(r"^include:(?=\s|$)(.*)$", ln))),
                       None)
        heads = [(i, m.group(1)) for i, ln in enumerate(lines) if (m := re.match(r"^([\w][\w .-]*):\s*$", ln))
                 and m.group(1) not in GITLAB_KEYS]
        for at in [i for i, ln in enumerate(lines) if re.match(rf"^(?:{'|'.join(GITLAB_JOB_WIDE_KEYS)}):(?=\s|$)", ln)]:
            name = lines[at].split(":", 1)[0]   # each block reaching every job, in file order (TOOL-dLinkedLibrary-84 S2)
            own = read_flow_step([ln.lower() for ln in [lines[at][len(name) + 1:]] + lines[at + 1:]])
            if own:   # the block line's own value, `<child>` its flow key or empty (TOOL-dLinkedLibrary-83 S2)
                inherited = f"opaque step {own[0]} {name}:{own[1]}"
                break
            kids = [i for i in range(at + 1, at + len(read_block(at)))
                    if lines[i].strip() and not lines[i].lstrip().startswith("#")]
            least = min((read_indent(lines[i]) for i in kids), default=0)
            reads = ([derive_block_lines(i) for i in kids if read_indent(lines[i]) == least
                      and re.match(rf"^\s*(?:{'|'.join(GITLAB_DEFAULT_KEYS)}):", lines[i])] if name == "default"
                     else [derive_block_lines(at)] if name in GITLAB_DEFAULT_KEYS else [])   # S3: a global script key
            joined += [ln for got, _key in reads for ln in got]
            joined_split = joined_split or next((key for _got, key in reads if key), None)
            applied = applied or (read_ci_credential(at) if name == "variables" else next(   # TOOL-dLinkedLibrary-79 S2
                (f"unreadable credentials {m.group(1)}" for i in kids if read_indent(lines[i]) == least
                 and (m := re.match(r"^\s*(secrets|id_tokens):(?=\s|$)", lines[i].lower()))), None)
                if name == "default" else None)
            hit = next(((i, s) for i in kids if (s := read_opaque_step([derive_ci_line(lines[i].lower())])
                                                  or read_flow_step([lines[i].lower()]))), None)   # S1: each line's whole value
            if hit:   # every line below the block, named by the innermost key holding the hit (TOOL-dLinkedLibrary-91 S6)
                m = re.match(r"^\s*(?:-\s+)?([^\s:]+):", lines[hit[0]])
                child = (m.group(1) if m else read_parent_key(hit[0], at) or "").lower()
                inherited = f"opaque step {hit[1][0]} {name}:{child}"
                break
        owned = {n for i, _job in heads for n in range(i, i + len(read_block(i)))}   # S3: a `$[[` outside every job
        inherited = inherited or read_ci_interpolation([ln.lower() for n, ln in enumerate(lines) if n not in owned])
    else:
        github = True
        at = next((i for i, ln in enumerate(lines) if re.match(r"^jobs:\s*$", ln)), None)
        if at is not None:
            body = [(i, ln) for i, ln in enumerate(lines[at + 1:], at + 1) if ln.strip() and not ln.lstrip().startswith("#")]
            stop = next((i for i, ln in body if read_indent(ln) == 0), len(lines))
            inner = [(i, ln) for i, ln in body if i < stop]
            least = min((read_indent(ln) for _i, ln in inner), default=0)
            heads = [(i, m.group(1)) for i, ln in inner
                     if read_indent(ln) == least and (m := re.match(r"^\s*([\w.-]+):", ln))]
    top = next((i for i, ln in enumerate(lines) if re.match(r"^permissions:", ln)), None)
    workflow_grant = read_ci_grant(read_block(top)) if github and top is not None else None
    env = next((i for i, ln in enumerate(lines) if re.match(r"^env:(?=\s|$)", ln)), None)
    if github and env is not None:   # the workflow-level `env:` (TOOL-dLinkedLibrary-79 S1)
        applied = read_secret(read_block(env))

    def read_block_credential(i):   # the reason a block applied to the job gives, last in its chain (TOOL-dLinkedLibrary-79 S3)
        if github:
            return applied
        own = next((said for n in range(i + 1, i + len(read_block(i))) if azure   # the job's own block: a group or an
                    and re.match(r"^\s*variables:(?=\s|$)", lines[n])             # unread form (TOOL-dLinkedLibrary-81 S2)
                    and (said := read_ci_credential(n, names=False))), None)
        stage = next((n for n in range(i - 1, -1, -1) if n in stages and read_indent(lines[n]) < read_indent(lines[i])),
                     None)
        return own or applied or stages.get(stage)

    def read_job_refusal(i):
        own, split = derive_block_lines(i)
        block = [derive_ci_line(ln) for ln in own + joined]
        hit = next((p for p in CI_REFUSE_PATTERNS if any(p in ln for ln in block)), None)
        if hit:
            return hit
        if split := split or joined_split:   # after the patterns, before each dialect's tests (TOOL-dLinkedLibrary-78 F3)
            return f"unreadable multi-line scalar {split}"
        if not github:
            if step := read_opaque_step(block[1:]):
                return f"opaque step {step[0]} {step[1]}".rstrip()
            if tagged and (step := read_ci_interpolation(block)):   # GitLab, the key line too (TOOL-dLinkedLibrary-89 S2)
                return step
            names =(next(g for g in m.groups() if g) for ln in block for m in CI_VARIABLE_RE.finditer(ln))
            if said := next((f"unreadable credentials {n}" for n in names if any(w in n for w in CI_CREDENTIAL_WORDS)),
                            None):
                return said
            if tagged:   # GitLab: a credential the job's key delivers (TOOL-dLinkedLibrary-74 S18)
                return next((f"unreadable credentials {m.group(1)}" for ln in block[1:]
                             if (m := re.match(r"^\s*(secrets|id_tokens):(?=\s|$)", ln))), None)
            return None
        grants = [g for g in (read_ci_grant(block), workflow_grant) if g]
        if grants:
            return "write-all" if "write-all" in grants else grants[0]
        if secret := read_secret(block):
            return secret
        if any(re.match(r"^\s*secrets:\s*inherit\s*(?:#.*)?$", ln) for ln in block):
            return "secrets inherit"
        if top is None and not any(re.match(r"^\s*permissions:", ln) for ln in block):   # TOOL-dLinkedLibrary-64 S9
            return "no permissions block — default token grant unknown"
        return None

    if brk:   # S2: a hidden key leaves every other file-wide reading unknown; 102 S5: the file is always a row
        return derive_ci_file_refusal(["(file)", *(job for _i, job in heads)],
                                      f"unreadable line break U+{ord(brk.group(0)):04X}")
    if include is not None:   # an included file may define or override any job by name
        return derive_ci_file_refusal([job for _i, job in heads], f"opaque step include {include}".rstrip())
    if extends is not None:   # the extended template supplies the whole pipeline
        return derive_ci_file_refusal([job for _i, job in heads], f"opaque step extends {extends}".rstrip())
    if inherited:   # a job-wide block reaches every job
        return derive_ci_file_refusal([job for _i, job in heads], inherited)
    return [(job, f"opaque step template {templates[i].lower()}".rstrip() if i in templates
             else read_job_refusal(i) or read_block_credential(i)) for i, job in heads]


def scan_practices(root, sha) -> list:
    """Every practice of the tree at `sha`, read and never run: `{class, practice, instances, paths, state}` each,
    outside the memory root and the kits' tool root (TOOL-dLinkedLibrary-8 S4)."""
    mem, tool = read_memory_root(root), derive_tool_root()

    def check_outside(p):
        return not any(p == r or p.startswith(r + "/") for r in (mem, tool) if r)

    paths = [p for p in run_git(root, "ls-tree", "-r", "-z", "--name-only", sha).split("\0") if p and check_outside(p)]
    found, tools = [], {}
    for p in paths:
        base = p.rsplit("/", 1)[-1]
        name = next((n for pat, n in LINT_FILES if fnmatch.fnmatchcase(base, pat)), None)
        if name:
            tools.setdefault(name, []).append(p)
        if base == "pyproject.toml":
            try:
                table = tomllib.loads(read_blob(root, sha, p)).get("tool") or {}
            except tomllib.TOMLDecodeError:
                table = {}
            for linter in sorted(t for t in table if t in PYPROJECT_LINTERS):
                tools.setdefault(linter, []).append(p)
    found += [("lint-config", n, ps, None) for n, ps in sorted(tools.items())]
    for p in paths:
        if any(fnmatch.fnmatchcase(p, g) and p.count("/") == g.count("/") for g in CI_WORKFLOWS):
            found += [("ci-job", f"{p}#{job}", [p], refused) for job, refused in read_ci_jobs(read_blob(root, sha, p), p)]
    docs = {}
    for p in paths:
        dirs = p.split("/")[:-1]
        at = next((n for n in range(len(dirs), 0, -1) if dirs[n - 1] in DECISION_DIRS), None)
        if at:
            docs.setdefault("/".join(dirs[:at]), []).append(p)
        elif p.rsplit("/", 1)[-1] == "DECISIONS.md":
            docs.setdefault(p, []).append(p)
    found += [("decision-doc", d, ps, None) for d, ps in sorted(docs.items())]
    owners = [p for p in paths if p in CODEOWNERS]
    found += [("codeowners", "CODEOWNERS", owners, None)] if owners else []
    excluded = [f":(exclude){r}" for r in (mem, tool) if r]
    for marker in MARKERS:
        hits = []
        for line in run_git(root, "grep", "-c", "-F", "-e", marker, sha, "--", ".", *excluded).splitlines():
            where, _c, count = line.rpartition(":")
            if count.isdigit():
                hits.append((where.split(":", 1)[1] if where.startswith(sha) else where, int(count)))
        if hits:
            found.append(("comment-convention", marker, [p for p, _n in hits], None, sum(n for _p, n in hits)))
    found += [("instruction-file", p, [p], None) for p in paths if p in INSTRUCTION_FILES]
    return [{"class": f[0], "practice": f[1], "paths": f[2], "instances": f[4] if len(f) > 4 else len(f[2]),
             "state": f"refused: {f[3]}" if f[3] else "importable"} for f in found]


def derive_practice_rank(practices) -> list:
    """`practices` ordered by instances, largest first, then class and name, each given its `rank` from 1."""
    ordered = sorted(practices, key=lambda p: (-p["instances"], CLASSES.index(p["class"]), p["practice"]))
    return [dict(p, rank=n) for n, p in enumerate(ordered, 1)]


def render_paths(paths) -> str:
    """At most `PATHS_SHOWN` paths, then `+<n>` for the rest."""
    shown = ", ".join(paths[:PATHS_SHOWN])
    return shown + (f" +{len(paths) - PATHS_SHOWN}" if len(paths) > PATHS_SHOWN else "")


def read_build_records(root, build, kind) -> list:
    """`[{path, stem, fields}]` of the build's tracked `kind` records in mint order."""
    grammar = build_records.derive_record_name(kind)
    tracked = run_git(root, "ls-files", "-z", "--", f"{read_memory_root(root)}/builds/{build}/build/").split("\0")
    found = [(p, m) for p in tracked if p and (m := grammar.search(p))]
    out = []
    for rel, m in sorted(found, key=lambda pm: (pathlib.PurePosixPath(pm[0]).name[:10], int(pm[1].group("n")))):
        p = pathlib.Path(root, rel)
        if p.is_file():
            text = p.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
            fields = {f.group(1): f.group(2).strip() for ln in text.split("\n") if (f := build_records.FIELD.match(ln))}
            out.append({"path": rel, "stem": p.stem, "fields": fields})
    return out


def read_named_records(root, build, suffix) -> list:
    """The build's tracked `build/` records whose name ends `-<suffix>.md`, sorted."""
    tracked = run_git(root, "ls-files", "-z", "--", f"{read_memory_root(root)}/builds/{build}/build/").split("\0")
    return sorted(p for p in tracked if p.endswith(f"-{suffix}.md"))


def check_lease(root, build) -> None:
    """ValueError where a mint under `build` would be the build lease's: a session holding the lease is no owner."""
    _lines, made_by = build_records.read_mint_authority(root, build)
    if made_by.startswith("lease-"):
        raise ValueError(f"the build lease of {build} is held by this session, and a ruling is the owner's, never "
                         f"a lease holder's")


def print_written(written) -> int:
    """One door result printed: the authority's lines, then `<word> <path>`; 4 where the mint waits."""
    word, said, _key, lines = written
    for line in lines:
        print(f"{SAY}: {line}")
    print(f"{SAY}: {word} {said}")
    return 4 if word == "waiting" else 0


# ------------------------------------------------------------------------------------------ census
def run_census(root, build, unit) -> int:
    """`census`: one census record per practice at HEAD, caused by `unit`, ranked."""
    sha = run_git(root, "rev-parse", "HEAD").strip()
    if not sha:
        raise ValueError("HEAD names no commit, so there is no tree to take a census of")
    ranked = derive_practice_rank(scan_practices(root, sha))
    if not ranked:
        print(f"{SAY}: census · no practice found at {sha[:8]}, so no census record is written")
    for p in ranked:
        fields = [("Class", p["class"]), ("Practice", p["practice"]), ("Instances", str(p["instances"])),
                  ("Paths", render_paths(p["paths"])), ("Rank", str(p["rank"])), ("State", p["state"]),
                  ("Taken at", sha[:8])]
        rc = print_written(build_records.write_new_record(root, "census", build, unit, f"{p['class']} {p['practice']}",
                                                          fields, caused_by=unit))
        if rc:
            return rc
    print(f"{SAY}: heat — not installed: the ranking by keys times reads is dTendedCadence's maintain.retrofit-heat")
    return 0


# ------------------------------------------------------------------------------------------ practices
def run_practices(root, build, unit, rule, reason) -> int:
    """`practices`: the unruled practices listed, or `--rule` written."""
    from tree_lib import read_policy_value   # noqa: E402  the kit's one policy read
    value = read_key(lambda: read_policy_value("retrofit.practice-pending", root), "retrofit.practice-pending",
                     "alongside")
    if value not in PENDING:
        raise ValueError(f"retrofit.practice-pending reads {value!r}, outside {' | '.join(PENDING)}")
    census = read_build_records(root, build, "census")
    by_stem = {c["stem"]: c for c in census}

    def derive_identity(c):
        return c["fields"].get("Class"), c["fields"].get("Practice")

    ruled = {derive_identity(by_stem[r["fields"]["Subject"]]): r["stem"] for r in read_build_records(root, build, "ruling")
             if r["fields"].get("Subject") in by_stem}
    if rule is None:
        latest = {derive_identity(c): c for c in census}
        pending = sorted((c for k, c in latest.items() if k not in ruled),
                         key=lambda c: int(c["fields"].get("Rank", "0") or 0))
        recommend, reads = PENDING[value]
        print(f"{SAY}: practices · retrofit.practice-pending {value} · rulings {' · '.join(PRACTICE_RULINGS)}")
        for c in pending:
            f = c["fields"]
            print(f"{SAY}: practice {c['stem']} · {f.get('Class')} {f.get('Practice')} · rank {f.get('Rank')} · "
                  f"{f.get('State')} · recommend {recommend} · reads {reads}")
        if not pending:
            print(f"{SAY}: practices · none unruled" + ("" if census else ": no census record yet, run adopt census"))
        return 0
    target, ruling = rule
    stem = pathlib.PurePosixPath(target.replace("\\", "/")).name.removesuffix(".md")
    c = by_stem.get(stem)
    if c is None:
        raise ValueError(f"--rule {target} names no census record of {build}")
    if ruling not in PRACTICE_RULINGS:
        raise ValueError(f"--rule {ruling} is no practice ruling: {' | '.join(PRACTICE_RULINGS)}")
    if derive_identity(c) in ruled:
        raise ValueError(f"{c['fields'].get('Practice')} is ruled already, by {ruled[derive_identity(c)]}, and a practice "
                         f"takes one ruling")
    if ruling == "import" and c["fields"].get("State", "").startswith("refused"):
        raise ValueError(f"{c['fields'].get('Practice')} reads {c['fields']['State']}, and a refused job is never "
                         f"imported")
    if not (reason or "").strip():
        raise ValueError("--reason <text> is required: a ruling says why")
    check_lease(root, build)
    return print_written(build_records.write_new_record(
        root, "ruling", build, unit, f"{ruling} {c['fields'].get('Practice')}",
        [("Subject", stem), ("Ruling", ruling), ("Ruled by", "owner"), ("Reason", reason.strip())], caused_by=stem))


# ------------------------------------------------------------------------------------------ decisions
def derive_candidate_id(source, anchor) -> str:
    """The first `ID_HEX` hex of the SHA-1 of `<source>#<anchor>`."""
    return hashlib.sha1(f"{source}#{anchor}".encode("utf-8")).hexdigest()[:ID_HEX]


def derive_anchor(text) -> str:
    """A heading's anchor: lower case, each run of other characters one `-`."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "section"


def read_candidates(root, build, value, sha) -> list:
    """`[{id, source, text}]`: each decision document's `##` sections, or its H1 where it has none, and under
    `docs-and-trailers` each `Decided` trailer at HEAD; a candidate `read_decision_lifecycle` reads `rejected`
    left out."""
    import commit_trailers  # noqa: E402  the trailer reader beside this file
    docs = sorted({p for pr in scan_practices(root, sha) if pr["class"] == "decision-doc" for p in pr["paths"]})
    out = []
    for path in docs:
        heads, fence = [], False
        for line in read_blob(root, sha, path).replace("\r\n", "\n").split("\n"):
            if line.startswith(("```", "~~~")):
                fence = not fence
            elif not fence and (m := re.match(r"^(#{1,2}) +(\S.*?)\s*#*\s*$", line)):
                heads.append((len(m.group(1)), m.group(2)))
        level = 2 if any(n == 2 for n, _t in heads) else 1
        for _n, text in [h for h in heads if h[0] == level][: None if level == 2 else 1]:
            anchor = derive_anchor(text)
            out.append({"id": derive_candidate_id(path, anchor), "source": f"{path}#{anchor}", "text": text})
    if value == "docs-and-trailers":
        for commit in commit_trailers.read_commits(root, ["HEAD"], ["Decided"]):
            for said in commit["trailers"]["Decided"]:
                source = f"commit:{commit['sha'][:8]}"
                out.append({"id": derive_candidate_id(source, said), "source": source, "text": said})
    rejected = {i for i, life in read_decision_lifecycle(root, build).items() if life == "rejected"}
    return [c for c in out if c["id"] not in rejected and "\t" not in c["text"]]


def derive_ratify_listing(routes, value) -> list:
    """The ids `--ratify` lists under `retrofit.decisions = value`: none under `author-rubric`, else each settled
    `major` or `split`."""
    if value == "author-rubric":
        return []
    return [i for i, (settled, major) in routes.items() if major or settled == "split"]


def read_routing_rows(root, build) -> list:
    """`[{record, id, source, a, b, settled, major, origin, lifecycle}]` of every tracked routing record of the
    build, in name order."""
    out = []
    for rel in read_named_records(root, build, ROUTING):
        p = pathlib.Path(root, rel)
        text = p.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n") if p.is_file() else ""
        out += [dict(m.groupdict(), record=p.stem) for ln in text.split("\n") if (m := ROW_RE.match(ln))]
    return out


def read_decision_lifecycle(root, build) -> dict:
    """`{candidate id: rejected | reconstructed}` over the build's routing records: `rejected` where a `declined`
    ruling's `Subject` names `<routing record>#<id>`, else `reconstructed`. Derived; no record is rewritten."""
    declined = {r["fields"].get("Subject") for r in read_build_records(root, build, "ruling")
                if r["fields"].get("Ruling") == "declined"}
    return {r["id"]: "rejected" if f"{r['record']}#{r['id']}" in declined else "reconstructed"
            for r in read_routing_rows(root, build)}


def run_budget(root, *args) -> tuple:
    """`(exit, output)` of the loop kit's `budget.py <args>` at `root`, found by `resolve_kit_dir`, since no kit
    imports a sibling; LookupError where it does not resolve."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    tool = resolve_kit_dir("loop", "budget.py", KIT) / "budget.py"
    p = subprocess.run([sys.executable, str(tool), *args], cwd=str(root), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    return p.returncode, (p.stdout + p.stderr).strip()


def read_round(root, build) -> tuple:
    """`(n, converging | non-converging)`, `budget.py count` over the decisions item; ValueError where it refuses."""
    rc, out = run_budget(root, "count", "--build", build, "--item", ITEM_DECISIONS)
    said = out.splitlines()[-1].split() if out else []
    if rc != 0 or len(said) != 2 or not said[0].isdigit():
        raise ValueError(f"budget.py count answered exit {rc}: {out[-300:]}")
    return int(said[0]), said[1]


def write_routing_record(root, build, unit, sha, cands, labels_a, labels_b, routes, kappa, rnd) -> int:
    """The adoption's routing record, written once and staged, never rewritten (S6, section 4 "The decisions"),
    each candidate's settled and `Major` columns from `routes`, `decision_rubric.derive_settled_rows`'."""
    rel = f"{read_memory_root(root)}/builds/{build}/build/{datetime.date.today().isoformat()}-build-{unit}-{ROUTING}.md"
    path = pathlib.Path(root, rel)
    if path.exists():
        raise ValueError(f"{rel} exists, and a landed routing record is never rewritten")
    _lines, made_by = build_records.read_mint_authority(root, build)
    census = read_build_records(root, build, "census")
    cause = census[-1]["stem"] if census else unit
    sources = sorted({c["source"].split("#", 1)[0] for c in cands.values()})
    head = [f"# {unit} — decision routing", f"kappa {kappa:.3f} over {len(cands)} candidates · round {rnd}", "",
            f"**Serves:** research {unit}", f"**Made-by:** {made_by}", f"**Caused-by:** {cause}",
            f"**Origin:** reconstructed@{sha[:8]} {' '.join(sources)}", "",
            "| Candidate | Source | Label A | Label B | Settled | Major | Origin | Lifecycle |",
            "|---|---|---|---|---|---|---|---|"]
    rows = [f"| `{i}` | {c['source']} | {labels_a[i]} | {labels_b[i]} | {routes[i][0]} | "
            f"{'yes' if routes[i][1] else 'no'} | reconstructed@{sha[:8]} {c['source'].split('#', 1)[0]} | "
            f"reconstructed |" for i, c in cands.items()]
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "x", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(head + rows) + "\n")
    refused = build_records.add_to_index(root, rel)
    if refused:
        path.unlink()
        raise ValueError(f"{rel} was not staged, so it was removed: {refused}")
    print(f"{SAY}: wrote {rel} · kappa {kappa:.3f} over {len(cands)} candidates · round {rnd}")
    return 0


def run_decisions(root, build, unit, a) -> int:
    """`decisions`: `--candidates`, `--rate` or `--ratify`, exactly one."""
    from tree_lib import read_policy_value   # noqa: E402  the kit's one policy read
    modes = [m for m, given in (("--candidates", a.candidates), ("--rate", a.rate), ("--ratify", a.ratify is not None))
             if given]
    if len(modes) != 1:
        raise ValueError("decisions takes one of --candidates, --rate <labels-a> <labels-b> and --ratify")
    value = read_key(lambda: read_policy_value("retrofit.decisions", root), "retrofit.decisions", "author-rubric")
    if value not in ("author-rubric", "docs-owner-ratifies", "docs-and-trailers"):
        raise ValueError(f"retrofit.decisions reads {value!r}, outside author-rubric | docs-owner-ratifies | "
                         f"docs-and-trailers")
    sha = run_git(root, "rev-parse", "HEAD").strip()
    if a.candidates:
        for c in read_candidates(root, build, value, sha):
            print(f"{c['id']}\t{c['text']}")
        return 0
    if a.rate:
        cands = {c["id"]: c for c in read_candidates(root, build, value, sha)}
        rows = [decision_rubric.read_label_rows(p) for p in a.rate]
        labels_a, labels_b = ({i: cls for i, (cls, _h) in r.items()} for r in rows)
        for side, labels in (("a", labels_a), ("b", labels_b)):
            if set(labels) != set(cands):
                raise ValueError(f"the labels of rater {side} cover {sorted(set(labels) ^ set(cands))[:5]} beside "
                                 f"or without the {len(cands)} candidates")
        kappa = decision_rubric.derive_kappa(labels_a, labels_b)
        if kappa < decision_rubric.PASS_KAPPA:
            rc, out = run_budget(root, "draw", "--build", build, "--cause", "re-dispatch", "--item", ITEM_DECISIONS)
            if rc == 3:
                print(f"{SAY}: decisions · kappa {kappa:.3f} below {decision_rubric.PASS_KAPPA} · nothing moved · the "
                      f"rework budget is exhausted, the bound: {out.splitlines()[0] if out else 'exhausted'}")
                return 3
            if rc != 0:
                raise ValueError(f"the re-dispatch draw was refused, so no round is counted: {out[-300:]}")
            n, word = read_round(root, build)
            if word == "non-converging":
                print(f"{SAY}: decisions · kappa {kappa:.3f} below {decision_rubric.PASS_KAPPA} · nothing moved · "
                      f"round {n} is past flow.route-backs, the exhausted bound: non-converging")
            else:
                print(f"{SAY}: decisions · kappa {kappa:.3f} below {decision_rubric.PASS_KAPPA} · nothing moved · "
                      f"revise the rubric and rate again · round {n} · converging")
            return 3
        n, _word = read_round(root, build)
        routes = decision_rubric.derive_settled_rows(*rows, split_major=False)
        return write_routing_record(root, build, unit, sha, cands, labels_a, labels_b, routes, kappa, n + 1)
    rows = read_routing_rows(root, build)
    ruled = {r["fields"].get("Subject") for r in read_build_records(root, build, "ruling")}
    routes = {r["id"]: (r["settled"], r["major"] == "yes") for r in rows if f"{r['record']}#{r['id']}" not in ruled}
    listed = derive_ratify_listing(routes, value)
    if not a.ratify:
        if value == "author-rubric":
            print(f"{SAY}: ratify · none: retrofit.decisions is author-rubric, so no reconstructed decision waits on "
                  f"the owner")
        for r in (r for r in rows if r["id"] in listed):
            print(f"{SAY}: ratify {r['id']} · {r['settled']} · {r['source']} · a {r['a']} · b {r['b']}")
        if value != "author-rubric" and not listed:
            print(f"{SAY}: ratify · none waiting")
        return 0
    if len(a.ratify) != 2 or a.ratify[1] not in CANDIDATE_RULINGS:
        raise ValueError(f"--ratify <candidate id> {'|'.join(CANDIDATE_RULINGS)} --reason <text>")
    cid, verdict = a.ratify
    if value == "author-rubric":
        raise ValueError("retrofit.decisions is author-rubric, so no reconstructed decision waits on the owner")
    row = next((r for r in rows if r["id"] == cid and cid in listed), None)
    if row is None:
        raise ValueError(f"{cid} is no candidate waiting on the owner: {' '.join(listed) or 'none waits'}")
    if not (a.reason or "").strip():
        raise ValueError("--reason <text> is required: a ruling says why")
    check_lease(root, build)
    return print_written(build_records.write_new_record(
        root, "ruling", build, unit, f"{verdict} {cid}",
        [("Subject", f"{row['record']}#{cid}"), ("Ruling", verdict), ("Ruled by", "owner"),
         ("Reason", a.reason.strip())], caused_by=row["record"]))


# ------------------------------------------------------------------------------------------ reconstruct
def write_landed_dossier(root, dossier, sha, sources) -> int:
    """`--land`: one returned dossier under the map's `features/`, its origin line under its H1, refusing a name
    the folder holds."""
    map_root = read_map_root(root)
    if map_root is None:
        raise ValueError("reconstruct — nothing: the codebase map is not installed, so no dossier lands")
    src = pathlib.Path(dossier)
    if not src.is_file():
        raise ValueError(f"--land {dossier} is no file")
    rel = f"{map_root}/features/{src.name}"
    dest = pathlib.Path(root, rel)
    if dest.exists():
        raise ValueError(f"{rel} exists, and a landed dossier is never overwritten")
    origin = build_records.derive_record_origin(root, (sha, sources))
    lines = src.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    at = next((n for n, ln in enumerate(lines) if ln.startswith("# ")), None)
    if at is None:
        raise ValueError(f"--land {dossier} has no H1 to set its origin under")
    lines[at + 1:at + 1] = [f"**Origin:** {origin}"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "x", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    refused = build_records.add_to_index(root, rel)
    if refused:
        dest.unlink()
        raise ValueError(f"{rel} was not staged, so it was removed: {refused}")
    print(f"{SAY}: landed {rel} · {origin}")
    return 0


def run_reconstruct(root, build, unit, a) -> int:
    """`reconstruct`: the brief under `retrofit.reconstruct`, or `--land`."""
    if a.land:
        if not a.reconstructed_from or not a.source:
            raise ValueError("--land <dossier> --reconstructed-from <sha> --source <path>... names its origin")
        return write_landed_dossier(root, a.land, a.reconstructed_from, a.source)
    from tree_lib import read_policy_value   # noqa: E402  the kit's one policy read
    value = read_key(lambda: read_policy_value("retrofit.reconstruct", root), "retrofit.reconstruct", "on-touch")
    if value == "on-touch":
        print(f"{SAY}: reconstruct — not run: retrofit.reconstruct is on-touch, so build.unit-pass reconstructs on "
              f"first touch")
        return 0
    if value not in ("at-adoption", "on-ask"):
        raise ValueError(f"retrofit.reconstruct reads {value!r}, outside on-touch | at-adoption | on-ask")
    census = read_build_records(root, build, "census")
    if not census:
        raise ValueError(f"no census record of {build}: run adopt census first")
    briefs = read_named_records(root, build, BRIEF)
    if value == "at-adoption" and briefs:
        raise ValueError(f"reconstruct ran at adoption already, its brief {briefs[-1]}; retrofit.reconstruct = "
                         f"\"on-ask\" runs it again")
    map_root = read_map_root(root)
    if map_root is None:
        print(f"{SAY}: reconstruct — nothing: the codebase map is not installed")
        return 0
    mem, tool = read_memory_root(root), derive_tool_root()
    tracked = [p for p in run_git(root, "ls-files", "-z").split("\0") if p]
    claims = "\n".join(pathlib.Path(root, p).read_bytes().decode("utf-8", "replace") for p in tracked
                       if p.startswith(f"{map_root}/features/") and p.endswith(".md") and pathlib.Path(root, p).is_file())
    code = [p for p in tracked if p.endswith(CODE_SUFFIXES)
            and not any(p.startswith(r + "/") for r in (mem, tool, map_root) if r)]
    kits = {}
    for p in (p for p in code if p not in claims):
        kits.setdefault(p.split("/", 1)[0] if "/" in p else ".", []).append(p)
    said = "; ".join(f"{k}: {' '.join(ps)}" for k, ps in sorted(kits.items())) or "none"
    for k, ps in sorted(kits.items()):
        print(f"{SAY}: reconstruct · {k} · {len(ps)} path(s) no dossier claims")
    name = f"{datetime.date.today().isoformat()}-build-{unit}-{BRIEF}"
    return print_written(build_records.write_new_record(root, "research", build, unit, "reconstruct brief",
                                                        [("Unclaimed", said)], name=name, caused_by=census[-1]["stem"]))


# ------------------------------------------------------------------------------------------ the CLI
def main(argv) -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    if argv == ["--selftest"]:
        check_suite_grant(os.path.basename(sys.argv[0]), "the adopt program selftest leg")
        return run_selftest()
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"]:
        return run_fixture(argv[2])
    if not argv or argv[0] not in VERBS:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    verb = argv[0]
    ap = argparse.ArgumentParser(prog=f"adopt_program.py {verb}", allow_abbrev=False)
    ap.add_argument("--build")
    ap.add_argument("--unit")
    if verb == "practices":
        ap.add_argument("--rule", nargs=2, metavar=("RECORD", "RULING"))
        ap.add_argument("--reason")
    elif verb == "decisions":
        ap.add_argument("--candidates", action="store_true")
        ap.add_argument("--rate", nargs=2, metavar=("LABELS_A", "LABELS_B"))
        ap.add_argument("--ratify", nargs="*")
        ap.add_argument("--reason")
    elif verb == "reconstruct":
        ap.add_argument("--land")
        ap.add_argument("--reconstructed-from")
        ap.add_argument("--source", action="extend", nargs="+", default=[])
    a = ap.parse_args(argv[1:])
    if not a.build or not a.unit:
        print(f"{SAY}: refused {verb} · --build <slug> and --unit <id> are required: the adoption's build and unit, "
              f"under whose claim every record is minted")
        return 2
    top = run_git(".", "rev-parse", "--show-toplevel").strip()
    if not top:
        print(f"{SAY}: refused {verb} · the working directory is in no git repository")
        return 2
    root = pathlib.Path(top)
    try:
        if not build_records.SLUG.match(a.build) or not pathlib.Path(root, read_memory_root(root), "builds",
                                                                         a.build).is_dir():
            raise ValueError(f"--build {a.build} names no build folder of this tree: the owner opens the adoption's "
                             f"build first")
        if verb == "census":
            return run_census(root, a.build, a.unit)
        if verb == "practices":
            return run_practices(root, a.build, a.unit, a.rule, a.reason)
        if verb == "decisions":
            return run_decisions(root, a.build, a.unit, a)
        return run_reconstruct(root, a.build, a.unit, a)
    except (ValueError, OSError) as exc:
        print(f"{SAY}: refused {verb} · {exc}")
        return 2


# ------------------------------------------------------------------------------------------ the fixture
FX_BUILD = "dAdoption"
FX_UNIT = "TOOL-dAdoption-1"
FX_SESSION = "s-adopt"
PLANTS = ("census", "practices", "split", "floor", "decline", "trailers", "reconstruct", "origin", "ci-census")
#: the `ci-census` plant's tree, CI files of the three dialects and no other practice (TOOL-dLinkedLibrary-51 S6,
#: TOOL-dLinkedLibrary-63 S4); its GitLab file's hidden `.publish` and the four jobs taking their text from it,
#: `release`, `spliced`, `merged` and `aliased`, are TOOL-dLinkedLibrary-71's AC1 and AC3; its Azure file's job
#: template `publish-job.yml` is TOOL-dLinkedLibrary-72's AC1; its GitLab `blank-script` and GitHub `blank-run`,
#: a `|` block holding a blank line, are TOOL-dLinkedLibrary-73's AC1, and its GitLab `item-script`, a `- |` item
#: holding one, that unit's AC2; its GitLab `comment-script` and `anchor-script` and GitHub `tag-run`, a key
#: header carrying a comment, an anchor or a tag, are TOOL-dLinkedLibrary-77's AC1, and its GitLab `anchor-item`,
#: a list-item header carrying an anchor and a comment, that unit's AC2; its GitLab `fold-script` and
#: `fold-tagged`, a `>` block under a bare header and under one with properties, are TOOL-dLinkedLibrary-78's AC1,
#: its GitHub `continued-run`, a backslash-continued command, that unit's AC2, its GitLab `fold-blank`, a `>`
#: block split by an empty line, its AC3, and its GitLab `split-item`, an item continued on a deeper line, its AC4,
#: and its GitLab `comment-item`, an item followed by a deeper comment-only line, is TOOL-dLinkedLibrary-86's AC3;
#: its GitHub `comment-run` and `anchor-run`, a `- run:` step header carrying a comment or an anchor, are
#: TOOL-dLinkedLibrary-85's AC1, `next-run`, a `- run: |` block ended by the next step, its AC3, and
#: `fold-sibling`, a `- run: >` block ended by the step's sibling key `shell:`, its AC4; its GitHub `ungranted`, a
#: job with no `permissions:` key in a workflow with none, `bracketed`, a `secrets['<name>']` read, and
#: `inherited`, a `secrets: inherit` key, are TOOL-dLinkedLibrary-64's AC7, every importable GitHub job granting
FX_CI_TREE = {
    ".gitlab-ci.yml": "default:\n  before_script:\n    - npm ci\n"
                      "publish:\n  script:\n    - npm ci\n    - npm publish\n"
                      "ship:\n  script: ./release.sh \"$CI_RELEASE_TOKEN\"\n"
                      "child:\n  trigger: group/downstream\n"
                      "test:\n  script:\n    - npm ci\n    - npm test -- --ref \"$CI_COMMIT_SHA\"\n"
                      ".publish: &publish\n  script: &publish_script\n    - npm publish\n"
                      "release:\n  extends: .publish\n"
                      "spliced:\n  script: !reference [.publish, script]\n"
                      "merged:\n  <<: *publish\n"
                      "aliased:\n  script: *publish_script\n"
                      "blank-script:\n  script: |\n    npm ci\n\n    npm publish\n"
                      "item-script:\n  script:\n    - npm ci\n    - |\n      cargo build\n\n      cargo publish\n"
                      "comment-script:\n  script: | # release\n    npm publish\n"
                      "anchor-script:\n  script: &rel |\n    npm publish\n"
                      "anchor-item:\n  script:\n    - npm ci\n    - &up |- # upload\n      cargo publish\n"
                      "fold-script:\n  script: >\n    npm\n    publish\n"
                      "fold-tagged:\n  script: &ship >- # ship\n    npm\n    publish\n"
                      "fold-blank:\n  script: >\n    npm\n\n    publish\n"
                      "split-item:\n  script:\n    - npm\n      publish\n"
                      "comment-item:\n  script:\n    - npm test\n      # note\n"
                      "oidc:\n  id_tokens:\n    ID_TOKEN_1:\n      aud: https://gitlab.com\n  script:\n    - ./release.sh\n"
                      "vault:\n  secrets:\n    DB_PASS:\n      vault: production/db@ops\n  script:\n    - ./release.sh\n",
    "azure-pipelines.yml": "jobs:\n"
                           "- job: crates\n  steps:\n  - bash: |\n      cargo build\n      cargo publish\n"
                           "- job: nuget\n  steps:\n  - task: NuGetCommand@2\n"
                           "- job: feed\n  steps:\n  - pwsh: ./push.ps1 -ApiKey $(NUGET_API_KEY)\n"
                           "- template: publish-job.yml\n",
    ".github/workflows/release.yaml": "on: push\njobs:\n  release:\n    runs-on: ubuntu-latest\n    steps:\n"
                                      "      - run: npm publish\n",
    ".github/workflows/ci.yml": "on: push\njobs:\n"
                                "  block:\n    runs-on: ubuntu-latest\n    steps:\n"
                                "      - run: |\n          npm ci\n          npm test\n          npm publish\n"
                                "  yarn:\n    runs-on: ubuntu-latest\n    steps:\n      - run: yarn publish\n"
                                "  push:\n    runs-on: ubuntu-latest\n    steps:\n      - run: git -C x push\n"
                                "  granted:\n    runs-on: ubuntu-latest\n    permissions:\n      contents: write\n"
                                "    steps:\n      - run: make\n"
                                "  secret:\n    runs-on: ubuntu-latest\n    steps:\n      - run: make\n"
                                "        env:\n          TOKEN: ${{ secrets.NPM_TOKEN }}\n"
                                "  test:\n    runs-on: ubuntu-latest\n    permissions:\n      contents: read\n"
                                "    steps:\n      - uses: actions/checkout@v4\n      - run: pytest\n"
                                "        env:\n          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}\n"
                                "  blank-run:\n    runs-on: ubuntu-latest\n    steps:\n"
                                "      - run: |\n          npm ci\n\n          npm publish\n"
                                "  tag-run:\n    runs-on: ubuntu-latest\n    steps:\n"
                                "      - run: !!str |2-\n          npm publish\n"
                                "  continued-run:\n    runs-on: ubuntu-latest\n    steps:\n"
                                "      - run: |\n          npm \\\n            publish\n"
                                "  comment-run:\n    runs-on: ubuntu-latest\n    steps:\n"
                                "      - run: | # release\n          npm publish\n"
                                "  anchor-run:\n    runs-on: ubuntu-latest\n    steps:\n"
                                "      - run: &a |\n          npm publish\n"
                                "  next-run:\n    runs-on: ubuntu-latest\n    permissions:\n      contents: read\n"
                                "    steps:\n      - run: |\n          npm test\n      - run: echo done\n"
                                "  ungranted:\n    runs-on: ubuntu-latest\n    steps:\n"
                                "      - run: gh pr merge --auto\n"
                                "  bracketed:\n    runs-on: ubuntu-latest\n    permissions:\n      contents: read\n"
                                "    steps:\n      - run: make\n        env:\n"
                                "          TOKEN: ${{ secrets['NPM_TOKEN'] }}\n"
                                "  inherited:\n    permissions:\n      contents: read\n"
                                "    uses: ./.github/workflows/pkg.yml\n    secrets: inherit\n"
                                "  fold-sibling:\n    runs-on: ubuntu-latest\n    steps:\n"
                                "      - run: >\n          npm\n          publish\n        shell: bash\n"
                                "      - run: echo done\n",
    ".github/workflows/pkg.yml": "on: push\npermissions:\n  packages: write\njobs:\n  build:\n"
                                "    runs-on: ubuntu-latest\n    steps:\n      - run: make\n"}
#: each `ci-census` practice and the `State` its census record reads, by criterion of TOOL-dLinkedLibrary-51 and
#: of TOOL-dLinkedLibrary-63; that unit's AC3 is `FX_CI_DEFAULT`, graded in process, and its AC7 is the page's;
#: and of TOOL-dLinkedLibrary-71, whose AC2 is `FX_CI_INCLUDE`, graded in process, and whose AC3 is 63's AC6 and the
#: `one record per job` case, which no row of the hidden `.publish` passes; and of TOOL-dLinkedLibrary-72, whose
#: AC2 and stage rows are `FX_CI_AZURE_TEMPLATES`, graded in process; and of TOOL-dLinkedLibrary-73, whose AC1 and
#: AC2 hold a job's block across a blank line and through a `- |` item; and of TOOL-dLinkedLibrary-77, whose AC1
#: and AC2 hold it under a key header and a list-item header carrying properties or a comment; and of
#: TOOL-dLinkedLibrary-78, whose AC1 to AC4 read a `>` block folded, a continued command joined, an empty line
#: kept, and a scalar split over lines refused; and of TOOL-dLinkedLibrary-86, whose AC3 reads an item followed by
#: a deeper comment-only line importable; and of TOOL-dLinkedLibrary-85, whose AC1, AC3 and AC4 read a
#: `- run:` step's block to its key's column, and whose AC2, no `ci.yml` job read as a split scalar, is graded beside
FX_CI_STATES ={"AC1": {".github/workflows/release.yaml#release": "refused: npm publish"},
                "AC2": {".github/workflows/ci.yml#block": "refused: npm publish"},
                "AC3": {".github/workflows/ci.yml#yarn": "refused: yarn publish",
                        ".github/workflows/ci.yml#push": "refused: git push"},
                "AC4": {".github/workflows/ci.yml#granted": "refused: contents: write",
                        ".github/workflows/pkg.yml#build": "refused: packages: write",
                        ".github/workflows/ci.yml#secret": "refused: secrets.npm_token"},
                "AC5": {".github/workflows/ci.yml#test": "importable"},
                "TOOL-dLinkedLibrary-63 AC1": {".gitlab-ci.yml#publish": "refused: npm publish"},
                "TOOL-dLinkedLibrary-63 AC2": {"azure-pipelines.yml#crates": "refused: cargo publish"},
                "TOOL-dLinkedLibrary-63 AC4": {".gitlab-ci.yml#child": "refused: opaque step trigger group/downstream",
                                               "azure-pipelines.yml#nuget": "refused: opaque step task nugetcommand@2"},
                "TOOL-dLinkedLibrary-63 AC5": {
                    ".gitlab-ci.yml#ship": "refused: unreadable credentials ci_release_token",
                    "azure-pipelines.yml#feed": "refused: unreadable credentials nuget_api_key"},
                "TOOL-dLinkedLibrary-63 AC6": {".gitlab-ci.yml#test": "importable"},
                "TOOL-dLinkedLibrary-71 AC1": {".gitlab-ci.yml#release": "refused: opaque step extends .publish",
                                               ".gitlab-ci.yml#spliced":
                                                   "refused: opaque step !reference [.publish, script]",
                                               ".gitlab-ci.yml#merged": "refused: opaque step << *publish",
                                               ".gitlab-ci.yml#aliased": "refused: opaque step alias *publish_script"},
                "TOOL-dLinkedLibrary-72 AC1": {
                    "azure-pipelines.yml#template publish-job.yml": "refused: opaque step template publish-job.yml"},
                "TOOL-dLinkedLibrary-73 AC1": {".gitlab-ci.yml#blank-script": "refused: npm publish",
                                               ".github/workflows/ci.yml#blank-run": "refused: npm publish"},
                "TOOL-dLinkedLibrary-73 AC2": {".gitlab-ci.yml#item-script": "refused: cargo publish"},
                "TOOL-dLinkedLibrary-77 AC1": {".gitlab-ci.yml#comment-script": "refused: npm publish",
                                               ".gitlab-ci.yml#anchor-script": "refused: npm publish",
                                               ".github/workflows/ci.yml#tag-run": "refused: npm publish"},
                "TOOL-dLinkedLibrary-77 AC2": {".gitlab-ci.yml#anchor-item": "refused: cargo publish"},
                "TOOL-dLinkedLibrary-78 AC1": {".gitlab-ci.yml#fold-script": "refused: npm publish",
                                               ".gitlab-ci.yml#fold-tagged": "refused: npm publish"},
                "TOOL-dLinkedLibrary-78 AC2": {".github/workflows/ci.yml#continued-run": "refused: npm publish"},
                "TOOL-dLinkedLibrary-78 AC3": {".gitlab-ci.yml#fold-blank": "importable"},
                "TOOL-dLinkedLibrary-78 AC4": {
                    ".gitlab-ci.yml#split-item": "refused: unreadable multi-line scalar script"},
                "TOOL-dLinkedLibrary-86 AC3": {".gitlab-ci.yml#comment-item": "importable"},
                "TOOL-dLinkedLibrary-85 AC1": {".github/workflows/ci.yml#comment-run": "refused: npm publish",
                                               ".github/workflows/ci.yml#anchor-run": "refused: npm publish"},
                "TOOL-dLinkedLibrary-85 AC3": {".github/workflows/ci.yml#next-run": "importable"},
                "TOOL-dLinkedLibrary-85 AC4": {".github/workflows/ci.yml#fold-sibling": "refused: npm publish"},
                "TOOL-dLinkedLibrary-64 AC7": {
                    ".github/workflows/ci.yml#ungranted":
                        "refused: no permissions block — default token grant unknown",
                    ".github/workflows/ci.yml#bracketed": "refused: secrets.npm_token",
                    ".github/workflows/ci.yml#inherited": "refused: secrets inherit",
                    ".github/workflows/ci.yml#test": "importable"},
                "TOOL-dLinkedLibrary-74 AC14": {".gitlab-ci.yml#oidc": "refused: unreadable credentials id_tokens",
                                                ".gitlab-ci.yml#vault": "refused: unreadable credentials secrets"}}
#: a `default:` whose `before_script:` publishes refuses every GitLab job, so it is a text of its own, read in
#: process by `read_ci_jobs`, and the reasons it gives (TOOL-dLinkedLibrary-63 AC3)
FX_CI_DEFAULT = ("default:\n  before_script:\n    - npm publish\ntest:\n  script:\n    - npm test\n",
                 [("test", "npm publish")])
#: a top-level `include:` refuses every GitLab job of its file, so it is a text of its own, read in process by
#: `read_ci_jobs`, and the reasons it gives (TOOL-dLinkedLibrary-71 AC2)
FX_CI_INCLUDE = ("include:\n  local: ci/shared.yml\ntest:\n  script:\n    - npm test\n",
                 [("test", "opaque step include")])
#: an Azure stage template beside a stage's jobs, and a top-level `extends:` template, each a text of its own, read
#: in process by `read_ci_jobs`, and the rows it gives, by case name (TOOL-dLinkedLibrary-72 AC1 to AC3)
FX_CI_AZURE_TEMPLATES = {
    "TOOL-dLinkedLibrary-72 stages": (
        "stages:\n- template: release-stage.yml\n- stage: test\n  jobs:\n  - job: unit\n    steps:\n"
        "    - script: npm test\n  - job: lint\n    steps:\n    - template: lint-steps.yml\n",
        [("template release-stage.yml", "opaque step template release-stage.yml"), ("unit", None),
         ("lint", "opaque step template lint-steps.yml")]),
    "TOOL-dLinkedLibrary-72 extends": (
        "extends:\n  template: base.yml\njobs:\n- job: unit\n  steps:\n  - script: npm test\n",
        [("unit", "opaque step extends base.yml")])}
#: a `!reference` and a merge key under `default:`, each refusing every GitLab job of its file, and an anchor there
#: refusing none, each a text of its own, read in process by `read_ci_jobs`, and the rows it gives, by case name
#: (TOOL-dLinkedLibrary-76 AC1 to AC3)
FX_CI_GITLAB_DEFAULTS = {
    "TOOL-dLinkedLibrary-76 AC1": (
        "default:\n  before_script: !reference [.publish, script]\n"
        ".publish:\n  script:\n    - npm publish\ntest:\n  script:\n    - npm test\n",
        [("test", "opaque step !reference default:before_script")]),
    "TOOL-dLinkedLibrary-76 AC2": (
        ".publish: &publish\n  script:\n    - npm publish\ndefault:\n  <<: *publish\n"
        "test:\n  script:\n    - npm test\n",
        [("test", "opaque step << default:<<")]),
    "TOOL-dLinkedLibrary-76 AC3": (
        "default:\n  before_script: &setup\n    - npm ci\ntest:\n  script:\n    - npm test\n",
        [("test", None)])}
#: an indirection on the `default:` line's own value, block or flow style, and a flow value holding none, each a
#: commit of its own over one scratch adopter, read by `scan_practices` in process, whose plain jobs `test` and
#: `lint` read the `State` named (TOOL-dLinkedLibrary-83 AC1 to AC4);
#: a `!reference` two flow depths down, named by its innermost key, one after a flow mapping's line break, and a glob
#: in a plain scalar, no alias (TOOL-dLinkedLibrary-91 AC7, AC9 and AC11); and an alias in each node-start position
#: but `key: `, after `- ` and alone on a continuation line under `before_script:`, and after `[`, `,` and `{` on the
#: `default:` line, each named by the key holding it (TOOL-dLinkedLibrary-95 AC1 and AC2)
FX_CI_DEFAULT_LINES = {
    "TOOL-dLinkedLibrary-83 AC1": (".base: &base\n  script:\n    - npm publish\ndefault: *base\n",
                                   "refused: opaque step alias default:"),
    "TOOL-dLinkedLibrary-83 AC2": ("default: !reference [.defaults]\n.defaults:\n  script:\n    - npm publish\n",
                                   "refused: opaque step !reference default:"),
    "TOOL-dLinkedLibrary-83 AC3": ("default: { before_script: !reference [.publish, script] }\n"
                                   ".publish:\n  script:\n    - npm publish\n",
                                   "refused: opaque step !reference default:before_script"),
    "TOOL-dLinkedLibrary-83 AC4": ("default: { image: node:20 }\n", "importable"),
    "TOOL-dLinkedLibrary-91 AC7": ("default: { cache: { key: !reference [.ck, key] } }\n.ck:\n  key: abc\n",
                                   "refused: opaque step !reference default:key"),
    "TOOL-dLinkedLibrary-91 AC9": ("default: { before_script:\n  !reference [.publish, script] }\n"
                                   ".publish:\n  script:\n    - npm publish\n",
                                   "refused: opaque step !reference default:before_script"),
    "TOOL-dLinkedLibrary-91 AC11 default": ("default: { before_script: [cp build/*.jar out] }\n", "importable"),
    "TOOL-dLinkedLibrary-95 AC1 list": (".setup_cmd: &setup npm publish\ndefault:\n  before_script:\n    - *setup\n",
                                        "refused: opaque step alias default:before_script"),
    "TOOL-dLinkedLibrary-95 AC1 value": (".setup_cmd: &setup npm publish\ndefault:\n  before_script:\n    *setup\n",
                                         "refused: opaque step alias default:before_script"),
    "TOOL-dLinkedLibrary-95 AC2 bracket": (".setup_cmd: &setup npm publish\ndefault: { before_script: [*setup] }\n",
                                           "refused: opaque step alias default:before_script"),
    "TOOL-dLinkedLibrary-95 AC2 comma": (".setup_cmd: &setup npm publish\n"
                                         "default: { before_script: [echo, *setup] }\n",
                                         "refused: opaque step alias default:before_script"),
    "TOOL-dLinkedLibrary-95 AC2 brace": (".setup_cmd: &setup npm publish\ndefault: { cache: {*setup : x} }\n",
                                         "refused: opaque step alias default:cache")}
#: an indirection or a publish in a job-wide top-level block other than `default:`, and such blocks holding
#: neither, each a commit of its own over one scratch adopter, read by `scan_practices` in process, whose plain
#: jobs `FX_CI_PLAIN_JOBS` names read the `State` named
#: (TOOL-dLinkedLibrary-84 AC1 to AC4); a glob in a plain scalar, no alias (TOOL-dLinkedLibrary-91 AC11)
FX_CI_JOB_WIDE = {
    "TOOL-dLinkedLibrary-84 AC1": (".creds: &creds\n  TWINE_PASSWORD: $PYPI_TOKEN\nvariables: *creds\n",
                                   "refused: opaque step alias variables:"),
    "TOOL-dLinkedLibrary-84 AC2": ("before_script: [npm publish]\n", "refused: npm publish"),
    "TOOL-dLinkedLibrary-84 AC3": ("workflow:\n  rules:\n    - variables: !reference [.vars, variables]\n"
                                   ".vars:\n  variables:\n    NODE_ENV: test\n",
                                   "refused: opaque step !reference workflow:variables"),
    "TOOL-dLinkedLibrary-84 AC4": ("image: node:20\nvariables:\n  NODE_ENV: test\n", "importable"),
    "TOOL-dLinkedLibrary-91 AC11 cache": ("cache: { paths: [vendor/*.so] }\n", "importable")}
#: the plain jobs either side of each `FX_CI_DEFAULT_LINES` and `FX_CI_JOB_WIDE` tree, and the command each runs
FX_CI_PLAIN_JOBS = {"TOOL-dLinkedLibrary-83": (("test", "npm test"), ("lint", "npm run lint")),
                    "TOOL-dLinkedLibrary-84": (("release", "./release.sh"), ("test", "npm test")),
                    "TOOL-dLinkedLibrary-91": (("test", "npm test"), ("lint", "npm run lint")),
                    "TOOL-dLinkedLibrary-95": (("test", "npm test"), ("lint", "npm run lint"))}
#: a GitLab `spec:` header document, then `---` and the jobs, each the whole file of a commit of its own over one
#: scratch adopter, read by `scan_practices` in process, and
#: the `State` each job reads: an interpolation in a job, one in a job-wide block, and none (TOOL-dLinkedLibrary-89 S6);
#: and a `spec:` header with no `---` after it, a job-wide block and never a job (TOOL-dLinkedLibrary-96 S15)
FX_CI_HEADERS = {
    "TOOL-dLinkedLibrary-89 AC1": ("spec:\n  inputs:\n    cmd:\n      default: npm publish\n---\n"
                                   "release:\n  script:\n    - \"$[[ inputs.cmd ]]\"\ntest:\n  script:\n    - npm test\n",
                                   {"release": "refused: opaque step inputs cmd", "test": "importable"}),
    "TOOL-dLinkedLibrary-89 AC2": ("spec:\n  inputs:\n    cmd:\n      default: npm publish\n---\n"
                                   "variables:\n  DEPLOY_CMD: $[[ inputs.cmd ]]\n"
                                   "release:\n  script:\n    - ./release.sh\ntest:\n  script:\n    - npm test\n",
                                   {"release": "refused: opaque step inputs cmd",
                                    "test": "refused: opaque step inputs cmd"}),
    "TOOL-dLinkedLibrary-89 AC3": ("spec:\n  inputs:\n    stage:\n      default: test\n---\n"
                                   "release:\n  script:\n    - ./release.sh\ntest:\n  script:\n    - npm test\n",
                                   {"release": "importable", "test": "importable"}),
    "TOOL-dLinkedLibrary-96 AC15": ("spec:\n  inputs:\n    stage:\n      default: test\n"
                                    "release:\n  script:\n    - ./release.sh\ntest:\n  script:\n    - npm test\n",
                                    {"release": "importable", "test": "importable"})}
#: an Azure file's two plain jobs after a pipeline-level block, `publish` and `test` (TOOL-dLinkedLibrary-81 S4)
FX_CI_AZURE_PLAIN_JOBS = ("jobs:\n- job: publish\n  steps:\n  - script: ./publish.sh\n"
                          "- job: test\n  steps:\n  - script: npm test\n")
#: a credential in a block applied to a job rather than on its lines: a GitLab top-level `variables:` and `default:`'s
#: `id_tokens:`, an Azure pipeline-level `variables:` and three stages' own, and a GitHub workflow-level `env:`, each
#: case the whole file at its path of a commit of its own over one scratch adopter, read by `scan_practices` in
#: process, and the `State` each job reads (TOOL-dLinkedLibrary-79 S4);
#: and an Azure `variables:` item outside the closed set the census reads, a pipeline-level `${{ if }}` item and key and
#: a stage-level `${{ each }}` item, beside a `- name:` item it reads (TOOL-dLinkedLibrary-81 S4); and an Azure
#: pipeline-level and a stage-level `- template:` variables item (TOOL-dLinkedLibrary-82 S4); and an Azure pipeline-level
#: `- foo: bar` item after a readable `- name:` control and a scalar `variables:` value, the closed set's unknown-key
#: and scalar branches (TOOL-dLinkedLibrary-87 S1, S2); and an Azure pipeline-level flow sequence and flow mapping value,
#: a stage-level flow item and an empty `variables: {}` (TOOL-dLinkedLibrary-88 S5); and an Azure pipeline-level flow
#: sequence, flow mapping and `{}` written on the line after a bare `variables:` key (TOOL-dLinkedLibrary-94 S4)
FX_CI_APPLIED_BLOCKS = {
    "TOOL-dLinkedLibrary-79 AC1 variables": (
        ".gitlab-ci.yml", "variables:\n  TWINE_PASSWORD: $PYPI_TOKEN\nrelease:\n  script:\n    - ./release.sh\n",
        {"release": "refused: unreadable credentials twine_password"}),
    "TOOL-dLinkedLibrary-79 AC1 default": (
        ".gitlab-ci.yml", "default:\n  id_tokens:\n    ID_TOKEN_1:\n      aud: https://gitlab.com\n"
                          "test:\n  script:\n    - npm test\n",
        {"test": "refused: unreadable credentials id_tokens"}),
    "TOOL-dLinkedLibrary-79 AC2 pipeline": (
        "azure-pipelines.yml", "variables:\n  NUGET_API_KEY: $(nugetKey)\njobs:\n- job: publish\n  steps:\n"
                               "  - script: ./publish.sh\n",
        {"publish": "refused: unreadable credentials nuget_api_key"}),
    "TOOL-dLinkedLibrary-79 AC2 stages": (
        "azure-pipelines.yml", "stages:\n- stage: a\n  variables:\n  - name: DEPLOY_TOKEN\n    value: x\n  jobs:\n"
                               "  - job: test_a\n    steps:\n    - script: npm test\n"
                               "- stage: b\n  variables:\n  - group: release-vars\n  jobs:\n"
                               "  - job: test_b\n    steps:\n    - script: npm test\n"
                               "- stage: c\n  jobs:\n  - job: test_c\n    steps:\n    - script: npm test\n",
        {"test_a": "refused: unreadable credentials deploy_token",
         "test_b": "refused: unreadable credentials group release-vars", "test_c": "importable"}),
    "TOOL-dLinkedLibrary-79 AC3": (
        ".github/workflows/release.yml", "on: push\npermissions:\n  contents: read\n"
                                         "env:\n  NPM_TOKEN: ${{ secrets.NPM_TOKEN }}\njobs:\n  release:\n"
                                         "    runs-on: ubuntu-latest\n    steps:\n      - run: ./release.sh\n",
        {"release": "refused: secrets.npm_token"}),
    "TOOL-dLinkedLibrary-81 AC1 list": (
        "azure-pipelines.yml", "variables:\n- ${{ if eq(variables['Build.SourceBranchName'], 'main') }}:\n"
                               "  - group: release-vars\n" + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "refused: unreadable variables item expression",
         "test": "refused: unreadable variables item expression"}),
    "TOOL-dLinkedLibrary-81 AC1 mapping": (
        "azure-pipelines.yml", "variables:\n  ${{ if eq(parameters.release, true) }}:\n    NUGET_API_KEY: $(nugetKey)\n"
                               + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "refused: unreadable variables item expression",
         "test": "refused: unreadable variables item expression"}),
    "TOOL-dLinkedLibrary-81 AC2": (
        "azure-pipelines.yml", "stages:\n- stage: a\n  variables:\n  - ${{ each v in parameters.vars }}:\n"
                               "    - name: ${{ v.key }}\n      value: ${{ v.value }}\n  jobs:\n"
                               "  - job: publish_a\n    steps:\n    - script: ./publish.sh\n"
                               "  - job: test_a\n    steps:\n    - script: npm test\n"
                               "- stage: b\n  jobs:\n  - job: publish_b\n    steps:\n    - script: ./publish.sh\n"
                               "  - job: test_b\n    steps:\n    - script: npm test\n",
        {"publish_a": "refused: unreadable variables item expression",
         "test_a": "refused: unreadable variables item expression", "publish_b": "importable", "test_b": "importable"}),
    "TOOL-dLinkedLibrary-81 AC3": (
        "azure-pipelines.yml", "variables:\n- name: BUILD_CONFIGURATION\n  value: Release\n" + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "importable", "test": "importable"}),
    "TOOL-dLinkedLibrary-82 AC1": (
        "azure-pipelines.yml", "variables:\n- template: release-vars.yml\n" + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "refused: unreadable credentials template release-vars.yml",
         "test": "refused: unreadable credentials template release-vars.yml"}),
    "TOOL-dLinkedLibrary-82 AC2": (
        "azure-pipelines.yml", "stages:\n- stage: a\n  variables:\n  - template: stage-vars.yml\n  jobs:\n"
                               "  - job: publish_a\n    steps:\n    - script: ./publish.sh\n"
                               "  - job: test_a\n    steps:\n    - script: npm test\n"
                               "- stage: b\n  jobs:\n  - job: publish_b\n    steps:\n    - script: ./publish.sh\n"
                               "  - job: test_b\n    steps:\n    - script: npm test\n",
        {"publish_a": "refused: unreadable credentials template stage-vars.yml",
         "test_a": "refused: unreadable credentials template stage-vars.yml",
         "publish_b": "importable", "test_b": "importable"}),
    "TOOL-dLinkedLibrary-87 AC1": (
        "azure-pipelines.yml", "variables:\n- name: CONFIG\n  value: Release\n- foo: bar\n" + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "refused: unreadable variables item foo", "test": "refused: unreadable variables item foo"}),
    "TOOL-dLinkedLibrary-87 AC2": (
        "azure-pipelines.yml", "parameters:\n- name: vars\n  type: object\nvariables: ${{ parameters.vars }}\n"
                               + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "refused: unreadable variables item expression",
         "test": "refused: unreadable variables item expression"}),
    "TOOL-dLinkedLibrary-88 AC1": (
        "azure-pipelines.yml", "variables: [ { group: release-vars } ]\n" + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "refused: unreadable variables item flow", "test": "refused: unreadable variables item flow"}),
    "TOOL-dLinkedLibrary-88 AC2": (
        "azure-pipelines.yml", "variables: { CONFIG: Release }\n" + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "refused: unreadable variables item flow", "test": "refused: unreadable variables item flow"}),
    "TOOL-dLinkedLibrary-88 AC3": (
        "azure-pipelines.yml", "stages:\n- stage: a\n  variables:\n  - { group: stage-vars }\n  jobs:\n"
                               "  - job: publish_a\n    steps:\n    - script: ./publish.sh\n"
                               "  - job: test_a\n    steps:\n    - script: npm test\n"
                               "- stage: b\n  jobs:\n  - job: publish_b\n    steps:\n    - script: ./publish.sh\n"
                               "  - job: test_b\n    steps:\n    - script: npm test\n",
        {"publish_a": "refused: unreadable variables item flow", "test_a": "refused: unreadable variables item flow",
         "publish_b": "importable", "test_b": "importable"}),
    "TOOL-dLinkedLibrary-88 AC5": (
        "azure-pipelines.yml", "variables: {}\n" + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "importable", "test": "importable"}),
    "TOOL-dLinkedLibrary-94 AC1": (
        "azure-pipelines.yml", "variables:\n  [ { group: release-vars } ]\n" + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "refused: unreadable variables item flow", "test": "refused: unreadable variables item flow"}),
    "TOOL-dLinkedLibrary-94 AC2": (
        "azure-pipelines.yml", "variables: # vars\n\n  # release settings\n  { CONFIG: Release }\n"
                               + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "refused: unreadable variables item flow", "test": "refused: unreadable variables item flow"}),
    "TOOL-dLinkedLibrary-94 AC4": (
        "azure-pipelines.yml", "variables:\n  {}\n" + FX_CI_AZURE_PLAIN_JOBS,
        {"publish": "importable", "test": "importable"})}
#: a CI file opening with U+FEFF and ending every line with CR LF, one per dialect, its first line a key that
#: refuses or holds every job, each case the whole file at its path of a commit of its own over one scratch
#: adopter, read by `scan_practices` in process, and the `State` each job reads (TOOL-dLinkedLibrary-90 S3)
FX_CI_BOM_TREES = {
    "TOOL-dLinkedLibrary-90 AC1": (
        ".gitlab-ci.yml", "﻿before_script: [npm publish]\r\ntest:\r\n  script:\r\n    - npm test\r\n"
                          "lint:\r\n  script:\r\n    - npm run lint\r\n",
        {"test": "refused: npm publish", "lint": "refused: npm publish"}),
    "TOOL-dLinkedLibrary-90 AC2": (
        "azure-pipelines.yml", "﻿extends:\r\n  template: base.yml\r\njobs:\r\n- job: test\r\n  steps:\r\n"
                               "  - script: npm test\r\n",
        {"test": "refused: opaque step extends base.yml"}),
    "TOOL-dLinkedLibrary-90 AC3": (
        ".github/workflows/release.yml", "﻿jobs:\r\n  release:\r\n    permissions:\r\n      contents: read\r\n"
                                         "    steps:\r\n      - run: npm publish\r\n  test:\r\n    permissions:\r\n"
                                         "      contents: read\r\n    steps:\r\n      - run: npm test\r\n",
        {"release": "refused: npm publish", "test": "importable"})}
#: a CI file LF-ended but for one planted U+0085, U+2028 or U+2029 hiding a top-level key in the line before it,
#: spelled as escapes so this file holds none, each case the whole file at its path of a commit of its own over one
#: scratch adopter, read by `scan_practices` in process, and the `State` each job reads (TOOL-dLinkedLibrary-93 S3),
#: the row `(file)` among them; the break hides a job head in the `header` case and every head in the `only` case, whose lines U+2028 alone ends
#: (TOOL-dLinkedLibrary-102 S4, S5)
FX_CI_BREAK_TREES = {
    **{f"TOOL-dLinkedLibrary-93 AC1 U+{ord(c):04X}": (
        ".gitlab-ci.yml", f"test:\n  script: [npm test]{c}include: remote.yml\nlint:\n  script: [npm run lint]\n",
        dict.fromkeys(("(file)", "test", "lint"), f"refused: unreadable line break U+{ord(c):04X}"))
       for c in ("\u0085", "\u2028", "\u2029")},
    "TOOL-dLinkedLibrary-93 AC2 GitHub": (
        ".github/workflows/ci.yml", "on: push\njobs:\n  test:\n    permissions:\n      contents: read\n    steps:\n"
                                    "      - run: npm test\u0085permissions: write-all\n",
        dict.fromkeys(("(file)", "test"), "refused: unreadable line break U+0085")),
    "TOOL-dLinkedLibrary-93 AC2 Azure": (
        "azure-pipelines.yml", "trigger: none\u0085extends:\n  template: base.yml\njobs:\n- job: test\n  steps:\n"
                               "  - script: npm test\n",
        dict.fromkeys(("(file)", "test"), "refused: unreadable line break U+0085")),
    "TOOL-dLinkedLibrary-102 AC3 header": (
        ".gitlab-ci.yml", "test:\n  script: [npm test]\u2028lint:\n  script: [npm run lint]\n",
        dict.fromkeys(("(file)", "test"), "refused: unreadable line break U+2028")),
    "TOOL-dLinkedLibrary-102 AC3 only": (
        ".gitlab-ci.yml", "test:\u2028  script: [npm test]\u2028lint:\u2028  script: [npm run lint]\u2028",
        {"(file)": "refused: unreadable line break U+2028"})}
FX_TREE ={".eslintrc.json": "{}\n",
           ".github/workflows/ci.yml": "on: push\njobs:\n  test:\n    runs-on: ubuntu-latest\n"
                                       "    permissions:\n      contents: read\n    steps:\n"
                                       "      - run: pytest\n  release:\n    runs-on: ubuntu-latest\n    steps:\n"
                                       "      - run: npm publish\n",
           "docs/adr/0001-use-tabs.md": "# Use tabs\n\nWe indent with tabs.\n",
           "CODEOWNERS": "* @owner\n",
           "CLAUDE.md": "# Instructions\n",
           "src/app.py": "# TODO(a): one\n# TODO(b): two\n# TODO(c): three\n"}


def run_tool(root, script, *args) -> tuple:
    """`(exit, output)` of `python <script> <args>` at `root`, as the fixture's session, with no GIT_ variable."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(CLAUDE_CODE_SESSION_ID=FX_SESSION, PYTHONIOENCODING="utf-8")
    p = subprocess.run([sys.executable, str(script), *args], cwd=str(root), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=600, env=env)
    return p.returncode, (p.stdout + p.stderr).strip()


def run_fixture_git(root, *args) -> str:
    """`git <args>` at `root`, raising where git refuses: a fixture that cannot be built is no verdict."""
    return subprocess.run(["git", *args], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                          check=True).stdout


def write_fixture_files(root, files, message) -> None:
    """`files` written at `root`, committed and pushed."""
    for rel, text in files.items():
        pathlib.Path(root, rel).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(root, rel).write_bytes(text.encode("utf-8"))
    run_fixture_git(root, "add", "--", *files)
    run_fixture_git(root, "commit", "-qm", message)
    run_fixture_git(root, "push", "-q", run_fixture_git(root, "remote").split()[0], "HEAD:refs/heads/main")


def write_fixture(top, tree) -> pathlib.Path:
    """A scratch adopter under `top`: a seed holding the memory-tree conf, the driver's conf, the adoption build
    with its unit's spec and its run-state file, this kit's registry and `tree`, pushed to a bare remote and
    cloned; -> the clone."""
    import record_kinds  # noqa: E402  the registry's path in an install
    seed = pathlib.Path(top, "seed")
    files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n', ".unattended.conf": 'RUN_CLAIMS="on"\n',
             f"memory/builds/{FX_BUILD}/README.md": f"---\nslug: {FX_BUILD}\n---\n\n# {FX_BUILD}\n",
             f"memory/builds/{FX_BUILD}/RUN.md": f"# {FX_BUILD} — run state\n",
             f"memory/builds/{FX_BUILD}/spec/2026-12-01-spec-{FX_UNIT}.md":
                 f"# {FX_UNIT} — the adoption\n\n**Status:** INPROGRESS · rev-1 · 2026-12-01 · node d · Tier-2 · base 0123abcd\n",
             f"{record_kinds.derive_kit_rel()}/{record_kinds.REGISTRY}": (KIT / record_kinds.REGISTRY).read_bytes().decode("utf-8"),
             **tree}
    for rel, text in files.items():
        pathlib.Path(seed, rel).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(seed, rel).write_bytes(text.encode("utf-8"))
    for argv in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main"),
                 ("config", "user.name", "fx"), ("config", "user.email", "fx@example.invalid"),
                 ("config", "commit.gpgsign", "false"), ("config", "core.autocrlf", "false"),
                 ("add", "-A"), ("commit", "-qm", "the adopter")):
        run_fixture_git(seed, *argv)
    run_fixture_git(top, "init", "-q", "--bare", "--template=", "r.git")
    run_fixture_git(seed, "push", "-q", pathlib.Path(top, "r.git").as_posix(), "HEAD:refs/heads/main")
    run_fixture_git(pathlib.Path(top, "r.git"), "symbolic-ref", "HEAD", "refs/heads/main")
    run_fixture_git(top, "clone", "-q", "-c", "core.autocrlf=false", pathlib.Path(top, "r.git").as_posix(), "a")
    clone = pathlib.Path(top, "a")
    for argv in (("config", "user.name", "fx"), ("config", "user.email", "fx@example.invalid"),
                 ("config", "core.autocrlf", "false"), ("config", "commit.gpgsign", "false")):
        run_fixture_git(clone, *argv)
    return clone


def write_fixture_lease(clone) -> None:
    """The build lease of the adoption build taken by the fixture's session, pushed, as the door's lease
    reader reads it."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    loop = str(resolve_kit_dir("loop", "breakpoints.py", KIT))
    if loop not in sys.path:
        sys.path.insert(0, loop)
    from breakpoints import run_sourced   # noqa: E402  the driver's fleet tag, as the lease reader reads it
    _rc, tag = run_sourced(clone, "load_driver_conf >/dev/null 2>&1; resolve_fleet_tag 2>/dev/null")
    tag = tag.strip() or "-"
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    msg = (f"gov-claim {FX_BUILD}/build\n\nslug: {FX_BUILD}\nnode: {tag}\nhost: h\nsession: {FX_SESSION}\n"
           f"keepalive: k\nstatus: live\nlease-utc: {now}\nbeat-utc: {now}\nepoch: 1\nkind: build\nfleet-tag: {tag}\n"
           f"renews: yes")
    tree = subprocess.run(["git", "mktree"], cwd=str(clone), input="", capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout.strip()
    lease = run_fixture_git(clone, "commit-tree", tree, "-m", msg).strip()
    run_fixture_git(clone, "push", "-q", "-f", run_fixture_git(clone, "remote").split()[0], f"{lease}:refs/gov/leases/{FX_BUILD}/build")


def write_labels(path, rows) -> str:
    """A rater's labels file of `rows`, `(id, class)` each, in its fence; -> its path."""
    body = "".join(f"{i}\t{cls}\t-\n" for i, cls in rows)
    pathlib.Path(path).write_text(f"# labels\n\n```\n{body}```\n", encoding="utf-8")
    return str(path)


def run_fixture(plant) -> int:
    """One plant over a scratch adopter: its observations, then `held` or `MISSED`; exit 0 held, 1 missed, 2 the
    fixture could not be built."""
    if plant not in PLANTS:
        print(f"{SAY}: no plant {plant!r}; the plants are {', '.join(PLANTS)}")
        return 2
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    from deviation_join import remove_tree   # noqa: E402  the kit's fixture helper
    try:
        core = resolve_kit_dir("playbook", "core.py", KIT) / "core.py"
        budget = resolve_kit_dir("loop", "budget.py", KIT) / "budget.py"
        resolve_kit_dir("unattended", "unattended.sh", KIT)
    except LookupError as exc:
        print(f"{SAY}: fixture · {plant} · not built: {exc}")
        return 2
    top = pathlib.Path(tempfile.mkdtemp(prefix="adopt-"))
    bad = []
    me = KIT / "adopt_program.py"
    unit = ["--build", FX_BUILD, "--unit", FX_UNIT]

    def check(case, held, said=""):
        print(f"{SAY}: fixture · {plant} · {case} · {'held' if held else 'MISSED'}")
        if not held:
            bad.append(f"{case}: {said[-400:]}")

    try:
        tree = dict(FX_TREE) if plant in ("origin", "census", "practices", "reconstruct") else {}
        if plant in ("split", "floor", "decline"):
            n = 20 if plant == "split" else 3
            tree = {f"docs/adr/{i:04d}-d{i}.md": f"# Decision {i}\n\nText {i}.\n" for i in range(1, n + 1)}
        if plant == "trailers":
            tree = {"docs/adr/0001-d1.md": "# Decision 1\n"}
        if plant == "ci-census":
            tree = dict(FX_CI_TREE)
        a = write_fixture(top, tree)
        fx = globals()[f"check_{plant.replace('-', '_')}_plant"]
        fx(a, top, core, me, budget, unit, check)
    except (subprocess.CalledProcessError, OSError, ValueError, KeyError) as exc:
        print(f"{SAY}: fixture · {plant} · not built: {exc}")
        remove_tree(top)
        return 2
    remove_tree(top)
    for why in bad:
        print(f"{SAY}: fixture · {plant} · MISSED {why}")
    print(f"{SAY}: fixture · {plant} · {'MISSED' if bad else 'held'}")
    return 1 if bad else 0


def read_status(a) -> list:
    """`git status --porcelain` lines at the clone."""
    return run_fixture_git(a, "status", "--porcelain").splitlines()


def check_census_plant(a, _top, core, _me, _budget, unit, check):
    """AC1: one census record per practice, the release job refused, the ranks, only new records in the status,
    a second run writing nothing, and no `--build` refused."""
    rc, out = run_tool(a, core, "adopt", "census", *unit)
    recs = read_build_records(a, FX_BUILD, "census")
    by = {r["fields"].get("Practice"): r["fields"] for r in recs}
    check("one record per practice", rc == 0 and len(recs) == 7 and out.count("adopt: wrote ") == 7, out)
    check("release refused", by.get(".github/workflows/ci.yml#release", {}).get("State") == "refused: npm publish"
          and by.get(".github/workflows/ci.yml#test", {}).get("State") == "importable", str(by))
    check("ranked by instances", by.get("TODO(", {}).get("Rank") == "1" and by.get("TODO(", {}).get("Instances") == "3",
          str(by.get("TODO(")))
    status = read_status(a)
    check("only new records", status and all(ln.startswith("A  ") and "-census-" in ln for ln in status), "\n".join(status))
    rc, out = run_tool(a, core, "adopt", "census", *unit)
    check("a second run writes nothing", rc == 0 and "adopt: wrote" not in out and out.count("adopt: exists") == 7, out)
    rc, out = run_tool(a, core, "adopt", "census", "--unit", FX_UNIT)
    check("no --build", rc == 2 and "--build" in out, out)


def check_ci_census_plant(a, top, core, _me, _budget, unit, check):
    """TOOL-dLinkedLibrary-51 AC1 to AC5, TOOL-dLinkedLibrary-63 AC1 to AC6, TOOL-dLinkedLibrary-71 AC1 to AC3,
    TOOL-dLinkedLibrary-72 AC1 to AC3, TOOL-dLinkedLibrary-73 AC1 and AC2, TOOL-dLinkedLibrary-77 AC1 and AC2,
    TOOL-dLinkedLibrary-78 AC1 to AC4, TOOL-dLinkedLibrary-85 AC1 to AC4 and TOOL-dLinkedLibrary-86 AC3:
    `core.py adopt census` over GitHub workflows, a `.gitlab-ci.yml` and an `azure-pipelines.yml`, each job's and job template's `State` as `FX_CI_STATES` names it, read back through
    `read_build_records`, no row for the hidden `.publish`; and `FX_CI_DEFAULT`, `FX_CI_INCLUDE` and each case of
    `FX_CI_AZURE_TEMPLATES` read in process; and TOOL-dLinkedLibrary-76 AC1 to AC3, each case of
    `FX_CI_GITLAB_DEFAULTS` read in process; and TOOL-dLinkedLibrary-83 AC1 to AC4, each case of
    `FX_CI_DEFAULT_LINES` a commit of its own over one scratch adopter, read by `scan_practices` in process,
    between a `test` and a `lint` job; and
    TOOL-dLinkedLibrary-84 AC1 to AC4, each case of `FX_CI_JOB_WIDE` a commit of its own over one scratch
    adopter, read by `scan_practices` in process, between a
    `release` and a `test` job, its only rows those two, so no job-wide block is graded as a job; and
    TOOL-dLinkedLibrary-91 AC7, AC9 and AC11, cases of both constants, each between a `test` and a `lint` job; and
    TOOL-dLinkedLibrary-95 AC1 and AC2, cases of `FX_CI_DEFAULT_LINES` holding an alias at each node-start position
    but `key: `, each between a `test` and a `lint` job; and
    TOOL-dLinkedLibrary-89 AC1 to AC3, each case of `FX_CI_HEADERS` the whole file of a commit of its own over one
    scratch adopter, read by `scan_practices` in process, its only
    rows its jobs, so no header document is graded as a job; and TOOL-dLinkedLibrary-96 AC15, a case of
    `FX_CI_HEADERS` whose `spec:` has no `---` after it, its only rows `release` and `test`, so a
    separator-less header is graded as a job-wide block, never a job; and TOOL-dLinkedLibrary-79 AC1 to AC3,
    TOOL-dLinkedLibrary-81 AC1 to AC3, TOOL-dLinkedLibrary-82 AC1 and AC2, TOOL-dLinkedLibrary-87 AC1 and AC2 and
    TOOL-dLinkedLibrary-88 AC1 to AC3 and AC5 and TOOL-dLinkedLibrary-94 AC1, AC2 and AC4, each case of
    `FX_CI_APPLIED_BLOCKS` the
    whole file at its path of a commit of its own over one scratch adopter, read by `scan_practices` in process;
    and TOOL-dLinkedLibrary-90 AC1 to AC3, each case of
    `FX_CI_BOM_TREES` one too; and TOOL-dLinkedLibrary-93 AC1 and AC2 and TOOL-dLinkedLibrary-102 AC3, each case of
    `FX_CI_BREAK_TREES` one too, its `(file)` row beside its jobs, and in the `only` case alone. Each case's
    commit holds the seed and its own file alone, and is reset to the seed after its read (TOOL-dLinkedLibrary-117).
    NOT CHECKED: the 51 cases run neither `adopt census`, its exit, the record door, its authority nor its mint; the
    plant's first census over `FX_CI_TREE` and the `census` plant observe those."""
    rc, out = run_tool(a, core, "adopt", "census", *unit)
    by = {r["fields"].get("Practice"): r["fields"].get("State") for r in read_build_records(a, FX_BUILD, "census")}
    want = {k: v for states in FX_CI_STATES.values() for k, v in states.items()}
    check("one record per job", rc == 0 and set(by) == set(want), out + str(by))
    for ac, states in FX_CI_STATES.items():
        check(ac, all(by.get(k) == v for k, v in states.items()), str({k: by.get(k) for k in states}))
    split = {k: v for k, v in by.items() if k.startswith(".github/workflows/ci.yml#")
             and v == "refused: unreadable multi-line scalar run"}
    check("TOOL-dLinkedLibrary-85 AC2", not split, str(split))
    text, reasons = FX_CI_DEFAULT
    said = read_ci_jobs(text, ".gitlab-ci.yml")
    check("TOOL-dLinkedLibrary-63 AC3", said == reasons, str(said))
    text, reasons = FX_CI_INCLUDE
    said = read_ci_jobs(text, ".gitlab-ci.yml")
    check("TOOL-dLinkedLibrary-71 AC2", said == reasons, str(said))
    for case, (text, rows) in FX_CI_AZURE_TEMPLATES.items():
        said = read_ci_jobs(text, "azure-pipelines.yml")
        check(case, said == rows, str(said))
    for case, (text, rows) in FX_CI_GITLAB_DEFAULTS.items():
        said = read_ci_jobs(text, ".gitlab-ci.yml")
        check(case, said == rows, str(said))
    trees = {}   # case -> (its path, the whole file, {job: State})
    for case, (text, state) in {**FX_CI_DEFAULT_LINES, **FX_CI_JOB_WIDE}.items():
        (first, run_first), (last, run_last) = FX_CI_PLAIN_JOBS[case.split()[0]]
        trees[case] = (".gitlab-ci.yml", f"{first}:\n  script:\n    - {run_first}\n{text}{last}:\n  script:\n"
                                         f"    - {run_last}\n", {first: state, last: state})
    trees.update({case: (".gitlab-ci.yml", text, states)   # the header written first, so each case is the whole file
                  for case, (text, states) in FX_CI_HEADERS.items()})
    trees.update(FX_CI_APPLIED_BLOCKS)
    trees.update(FX_CI_BOM_TREES)
    trees.update(FX_CI_BREAK_TREES)
    b = write_fixture(top / "cases", {})   # one seed-only adopter; each case a commit over it, then reset
    seed = run_fixture_git(b, "rev-parse", "HEAD").strip()
    for case, (path, text, states) in trees.items():
        pathlib.Path(b, path).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(b, path).write_bytes(text.encode("utf-8"))
        run_fixture_git(b, "add", "--", path)
        run_fixture_git(b, "commit", "-qm", case)
        sha = run_fixture_git(b, "rev-parse", "HEAD").strip()
        said = {p["practice"]: p["state"] for p in scan_practices(b, sha)}
        check(case, said == {f"{path}#{job}": s for job, s in states.items()}, str(said))
        run_fixture_git(b, "reset", "-q", "--hard", seed)


def check_practices_plant(a, _top, core, me, _budget, unit, check):
    """AC2: the listing under both values, the refused import, the second ruling, the owner proof and the lease."""
    rc, out = run_tool(a, me, "census", *unit)
    run_fixture_git(a, "commit", "-qm", "the census")
    by = {r["fields"].get("Practice"): r["stem"] for r in read_build_records(a, FX_BUILD, "census")}
    rc, out = run_tool(a, core, "adopt", "practices", *unit)
    listed = [ln for ln in out.splitlines() if ln.startswith("adopt: practice ")]
    check("listed alongside", rc == 0 and len(listed) == 7 and all("recommend alongside" in ln for ln in listed), out)
    write_fixture_files(a, {".governance/policy.toml": '[retrofit]\npractice-pending = "propose-retire"\n'}, "propose")
    rc, out = run_tool(a, core, "adopt", "practices", *unit)
    listed = [ln for ln in out.splitlines() if ln.startswith("adopt: practice ")]
    check("listed retire proposed", rc == 0 and len(listed) == 7 and all(
        "recommend retire · reads retire proposed" in ln for ln in listed) and "retired" not in out, out)
    rc, out = run_tool(a, me, "practices", *unit, "--rule", by[".github/workflows/ci.yml#release"], "import",
                       "--reason", "r")
    check("a refused job is never imported", rc == 2 and "never imported" in out, out)
    rc, out = run_tool(a, me, "practices", *unit, "--rule", by["eslint"], "alongside", "--reason", "kept")
    check("a ruling written", rc == 0 and "-ruling-1.md" in out, out)
    rc, out = run_tool(a, me, "practices", *unit, "--rule", by["eslint"], "retire", "--reason", "again")
    check("a second ruling refused", rc == 2 and "ruled already" in out, out)
    rc, out = run_tool(a, core, "adopt", "practices", *unit, "--rule", by["CODEOWNERS"], "alongside", "--reason", "r")
    check("no owner proof", rc == 2 and "owner proof" in out and len(read_build_records(a, FX_BUILD, "ruling")) == 1, out)
    write_fixture_lease(a)
    rc, out = run_tool(a, me, "practices", *unit, "--rule", by["CODEOWNERS"], "alongside", "--reason", "r")
    check("the lease holder is no owner", rc == 2 and "build lease" in out
          and len(read_build_records(a, FX_BUILD, "ruling")) == 1, out)


def read_candidate_ids(a, me, unit) -> tuple:
    """`(exit, [(id, text)], output)` of `--candidates`."""
    rc, out = run_tool(a, me, "decisions", *unit, "--candidates")
    return rc, [tuple(ln.split("\t", 1)) for ln in out.splitlines() if "\t" in ln], out


def check_split_plant(a, top, _core, me, _budget, unit, check):
    """AC3 (TOOL-dLinkedLibrary-8), at the twenty candidates TOOL-dLinkedLibrary-52 S1 plants: 18 agreed (5
    `major`, 5 `minor`, 4 `waiver`, 4 `process-rule`) and 2 split, so `agree` reads `kappa 0.867 over 20 rows ·
    pass` and `--rate` writes the routing record, both split rows settled `split` with `Major` `no`; `--ratify`
    lists none under `author-rubric` and the 5 major and 2 split under `docs-owner-ratifies` (S2)."""
    rc, cands, out = read_candidate_ids(a, me, unit)
    check("twenty candidates", rc == 0 and len(cands) == 20, out)
    ids = [i for i, _t in cands]
    agreed = [(c, c) for c in ("major",) * 5 + ("minor",) * 5 + ("waiver",) * 4 + ("process-rule",) * 4]
    pairs = list(zip(ids, agreed + [("major", "minor"), ("waiver", "process-rule")]))
    la = write_labels(top / "a.md", [(i, x) for i, (x, _y) in pairs])
    lb = write_labels(top / "b.md", [(i, y) for i, (_x, y) in pairs])
    said, _rc = decision_rubric.run_agree(la, lb)
    print(f"{SAY}: fixture · split · {said[0]}")
    check("the plant reaches the floor", said[0] == "kappa 0.867 over 20 rows · pass", "\n".join(said))
    rc, out = run_tool(a, me, "decisions", *unit, "--rate", la, lb)
    rows = {r["id"]: (r["settled"], r["major"]) for r in read_routing_rows(a, FX_BUILD)}
    check("routed", rc == 0 and "kappa 0.867 over 20 candidates" in out and len(rows) == 20, out)
    check("split never major", [rows.get(i) for i in ids[18:]] == [("split", "no")] * 2
          and [rows.get(i) for i in ids[:5]] == [("major", "yes")] * 5, str(rows))
    rc, out = run_tool(a, me, "decisions", *unit, "--ratify")
    check("none listed under author-rubric", rc == 0 and not any(i in out for i in ids), out)
    write_fixture_files(a, {".governance/policy.toml": '[retrofit]\ndecisions = "docs-owner-ratifies"\n'}, "ratifies")
    rc, out = run_tool(a, me, "decisions", *unit, "--ratify")
    listed = sorted(i for i in ids if f"{SAY}: ratify {i} · " in out)
    check("the 5 major and 2 split listed", rc == 0 and listed == sorted(ids[:5] + ids[18:]), out)


def check_floor_plant(a, top, _core, me, budget, unit, check):
    """AC4: a below-floor round draws one re-dispatch and counts `1 converging`; with `flow.route-backs = 1` the
    second counts `2 non-converging` and names the exhausted bound."""
    rc, cands, out = read_candidate_ids(a, me, unit)
    ids = [i for i, _t in cands]
    la = write_labels(top / "a.md", list(zip(ids, ("major", "minor", "waiver"))))
    lb = write_labels(top / "b.md", list(zip(ids, ("minor", "waiver", "major"))))
    rc, out = run_tool(a, me, "decisions", *unit, "--rate", la, lb)
    check("the agreement named", rc == 3 and "kappa -0.500 below" in out and "converging" in out
          and not read_named_records(a, FX_BUILD, ROUTING), out)
    rc, said = run_tool(a, budget, "count", "--build", FX_BUILD, "--item", ITEM_DECISIONS)
    check("one round counted", rc == 0 and said.splitlines()[-1:] == ["1 converging"], said)
    write_fixture_files(a, {".governance/policy.toml": "[flow]\nroute-backs = 1\n"}, "one route-back")
    rc, out = run_tool(a, me, "decisions", *unit, "--rate", la, lb)
    check("the bound named", rc == 3 and "flow.route-backs, the exhausted bound" in out, out)
    rc, said = run_tool(a, budget, "count", "--build", FX_BUILD, "--item", ITEM_DECISIONS)
    check("two rounds, non-converging", rc == 0 and said.splitlines()[-1:] == ["2 non-converging"], said)


def check_decline_plant(a, top, _core, me, _budget, unit, check):
    """AC5: a declined candidate reads `rejected`, its routing record's bytes unchanged, and is no candidate
    again."""
    write_fixture_files(a, {".governance/policy.toml": '[retrofit]\ndecisions = "docs-owner-ratifies"\n'}, "ratifies")
    rc, cands, out = read_candidate_ids(a, me, unit)
    ids = [i for i, _t in cands]
    rows = list(zip(ids, ("major", "minor", "waiver")))
    rc, out = run_tool(a, me, "decisions", *unit, "--rate", write_labels(top / "a.md", rows),
                       write_labels(top / "b.md", rows))
    routing = read_named_records(a, FX_BUILD, ROUTING)
    check("routed", rc == 0 and len(routing) == 1 and "kappa 1.000" in out, out)
    run_fixture_git(a, "commit", "-qm", "the routing record")
    before = pathlib.Path(a, routing[0]).read_bytes()
    rc, out = run_tool(a, me, "decisions", *unit, "--ratify")
    check("the major one listed", rc == 0 and f"adopt: ratify {ids[0]} · major" in out and ids[1] not in out, out)
    rc, out = run_tool(a, me, "decisions", *unit, "--ratify", ids[0], "declined", "--reason", "not ours")
    check("declined", rc == 0 and "-ruling-1.md" in out, out)
    check("rejected", read_decision_lifecycle(a, FX_BUILD).get(ids[0]) == "rejected"
          and pathlib.Path(a, routing[0]).read_bytes() == before, str(read_decision_lifecycle(a, FX_BUILD)))
    rc, again, out = read_candidate_ids(a, me, unit)
    check("never a candidate again", rc == 0 and ids[0] not in [i for i, _t in again] and len(again) == 2, out)


def check_trailers_plant(a, _top, _core, me, _budget, unit, check):
    """AC6: a `Decided:` trailer is a candidate under `docs-and-trailers` alone."""
    run_fixture_git(a, "commit", "-q", "--allow-empty", "-m", "decide\n\nDecided: tabs over spaces")
    write_fixture_files(a, {".governance/policy.toml": '[retrofit]\ndecisions = "docs-and-trailers"\n'}, "trailers")
    rc, cands, out = read_candidate_ids(a, me, unit)
    check("listed under docs-and-trailers", rc == 0 and "tabs over spaces" in [t for _i, t in cands], out)
    write_fixture_files(a, {".governance/policy.toml": '[retrofit]\ndecisions = "docs-owner-ratifies"\n'}, "docs")
    rc, cands, out = read_candidate_ids(a, me, unit)
    check("omitted under docs-owner-ratifies", rc == 0 and len(cands) == 1 and "tabs" not in out, out)


def check_reconstruct_plant(a, top, _core, me, _budget, unit, check):
    """AC7: nothing under the default; once under `at-adoption`, its brief caused by the newest census; again
    under `on-ask`; and `--land`, which never overwrites."""
    run_tool(a, me, "census", *unit)
    run_fixture_git(a, "commit", "-qm", "the census")
    newest = read_build_records(a, FX_BUILD, "census")[-1]["stem"]
    rc, out = run_tool(a, me, "reconstruct", *unit)
    check("not run under on-touch", rc == 0 and "reconstruct — not run" in out and not read_status(a), out)
    write_fixture_files(a, {".governance/policy.toml": '[retrofit]\nreconstruct = "at-adoption"\n'}, "at adoption")
    rc, out = run_tool(a, me, "reconstruct", *unit)
    check("no map, nothing", rc == 0 and "the codebase map is not installed" in out and not read_status(a), out)
    write_fixture_files(a, {".codebase-map.conf": "MAP_ROOT=memory/map\n", "src/other.py": "x = 1\n",
                            "memory/map/features/app.md": "# App\n\nClaims `src/app.py`.\n"}, "the map")
    rc, out = run_tool(a, me, "reconstruct", *unit)
    briefs = read_named_records(a, FX_BUILD, BRIEF)
    text = pathlib.Path(a, briefs[0]).read_text(encoding="utf-8") if briefs else ""
    check("the brief", rc == 0 and len(briefs) == 1 and "src/other.py" in text and "src/app.py" not in text
          and f"**Caused-by:** {newest}" in text, out + text)
    run_fixture_git(a, "commit", "-qm", "the brief")
    rc, out = run_tool(a, me, "reconstruct", *unit)
    check("once at adoption", rc == 2 and briefs and briefs[0] in out, out)
    write_fixture_files(a, {".governance/policy.toml": '[retrofit]\nreconstruct = "on-ask"\n'}, "on ask")
    rc, out = run_tool(a, me, "reconstruct", *unit)
    check("again on ask", rc == 0, out)
    dossier = pathlib.Path(top, "other.md")
    dossier.write_text("# Other\n\nThe other module.\n", encoding="utf-8")
    sha = run_fixture_git(a, "rev-parse", "HEAD").strip()
    land = ["--land", str(dossier), "--reconstructed-from", sha, "--source", "src/other.py"]
    rc, out = run_tool(a, me, "reconstruct", *unit, *land)
    dest = pathlib.Path(a, "memory/map/features/other.md")
    lines = dest.read_text(encoding="utf-8").split("\n") if dest.is_file() else []
    check("landed", rc == 0 and lines[:2] == ["# Other", f"**Origin:** reconstructed@{sha[:8]} src/other.py"], out)
    before = dest.read_bytes() if dest.is_file() else b""
    rc, out = run_tool(a, me, "reconstruct", *unit, *land)
    check("never overwritten", rc == 2 and "never overwritten" in out and dest.read_bytes() == before, out)


def check_origin_plant(a, _top, _core, _me, _budget, unit, check):
    """AC8: a typed Origin refused, `written` by default, a reconstruction verified, an unverifiable source
    refused, and an import outside the memory root."""
    door = KIT / "gov_record.py"
    sha = run_fixture_git(a, "rev-parse", "HEAD").strip()

    def write_census(practice, *more):
        return run_tool(a, door, "new", "census", *unit, "--title", practice, "--caused-by", FX_UNIT,
                        *(t for k, v in (("Class", "codeowners"), ("Practice", practice), ("Instances", "1"),
                                         ("Paths", "CODEOWNERS"), ("Rank", "1"), ("State", "importable"),
                                         ("Taken at", sha[:8])) for t in ("--field", f"{k}={v}")), *more)

    rc, out = write_census("p0", "--field", "Origin=written")
    check("a typed origin refused", rc == 2 and "--field Origin" in out, out)
    rc, out = write_census("p1")
    rel = out.split("wrote ", 1)[1].split(" ", 1)[0] if "wrote " in out else ""
    check("written", rc == 0 and rel and "- **Origin:** written\n" in pathlib.Path(a, rel).read_text(encoding="utf-8"), out)
    rc, out = write_census("p2", "--reconstructed-from", sha, "--source", "src/app.py")
    rel = out.split("wrote ", 1)[1].split(" ", 1)[0] if "wrote " in out else ""
    check("reconstructed", rc == 0 and rel and f"- **Origin:** reconstructed@{sha[:8]} src/app.py\n"
          in pathlib.Path(a, rel).read_text(encoding="utf-8"), out)
    rc, out = write_census("p3", "--reconstructed-from", sha, "--source", "src/absent.py")
    check("an unverifiable source refused", rc == 2 and "src/absent.py" in out, out)
    rc, out = write_census("p4", "--imported-from", "CLAUDE.md")
    rel = out.split("wrote ", 1)[1].split(" ", 1)[0] if "wrote " in out else ""
    check("imported", rc == 0 and rel and "- **Origin:** imported:CLAUDE.md\n"
          in pathlib.Path(a, rel).read_text(encoding="utf-8"), out)


def run_selftest() -> int:
    """Every plant, each held; one line per plant, then the summary. Exit 0 every plant held, else 1."""
    failed = []
    for plant in PLANTS:
        rc = run_fixture(plant)
        if rc != 0:
            failed.append(f"{plant} (exit {rc})")
    print(f"{SAY}: selftest · {len(PLANTS)} plant(s) · {'FAIL ' + ', '.join(failed) if failed else 'PASS'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
