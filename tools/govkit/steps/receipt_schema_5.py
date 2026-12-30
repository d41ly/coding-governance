#!/usr/bin/env python3
"""receipt_schema_5.py — the upgrade step `govkit/receipt-schema-5` (DEPL-dShippedRelease-25, S8).

    python <prefix>/govkit/steps/receipt_schema_5.py up|down|witness <target>
    python <prefix>/govkit/steps/receipt_schema_5.py --fixture --case <name>

It moves `<target>/.governance/install.json` between schema 4 and schema 5, which says where the install came from:
`release`, `install_from` and `source_remote` in place of `gov_source`, the path of the checkout that installed it,
then `superseded`, `deprecations`, `prior_commit` and `python_floor`. They stand ahead of `steps`, the last key.

THE UP exits 0 at schema 5 or above with a valid `install_from`, writing nothing; exits 1 below schema 4, which the step
`govkit/receipt-schema-4` lifts first; and otherwise writes the fields from this gov checkout: the release tag at the
receipt's `gov_commit` and the address of the checkout's remote, and nothing for what no older receipt recorded.
It reads no policy, since it installs nothing: the `update` that walks it writes the fields again for the commit it
moves to. On gov's own source-mode receipt it writes `source` and `.`, never a tag and never an address.

THE DOWN exits 0 at schema 4 or below without the fields; exits 1, writing nothing, above schema 5 or while `steps`
holds an applied row of a step declared after this one, or of one gov does not know, whose down is owed first, wherever the
row stands; and otherwise takes the fields out, sets schema 4 and puts `gov_source` back where it stood, the path of the
gov checkout running it, or `.` on a source receipt. Those are the up's input bytes for every receipt that checkout wrote. It reads no before-image: the walk writes the receipt again after
every step, so an image's after-hash would never match. THE WITNESS exits 0 at schema 5 or above with a valid `install_from`.

Every write is `json.dumps(receipt, indent=2) + "\\n"` through the one atomic writer beside govkit, so a kill leaves one
receipt or the other. Exit 0 done, 1 refused naming the receipt (nothing written) or a case that missed, 2 a usage error.

THE CASES each build a scratch gov and target of their own and print one line per observation. The last one is the same for
every case: no child of it inherited `GOVKIT_INSTALL_FROM`, which answers `install.from` ahead of the target's policy. Each
case runs with the variable assigned in this process, so a child started past the world's own environment shows it.
`--case env-grading` runs every case and reads that line alone, stopping at the first case that fails it.
"""

import contextlib
import json
import os
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import govkit  # noqa: E402 — the readers of the release tag, the remote and the floor, beside this step's directory
import upgrade_steps as steps  # noqa: E402

STEP_ID = "govkit/receipt-schema-5"
RECEIPT = ".governance/install.json"
SCHEMA = 5
FIELDS = steps.SOURCE_RECEIPT_KEYS


def test_applied(receipt: dict) -> bool:
    """Whether `receipt` is at schema 5 or above and names one of the three sources."""
    return govkit.test_receipt_sourced(receipt) and receipt.get("install_from") in govkit.load_receipt_fields().INSTALL_SOURCES


def cmd_up(receipt: dict):
    """(exit code, message, the receipt to write or None)."""
    s = receipt.get("schema", 1)
    if test_applied(receipt):
        return 0, f"schema {s} with `install_from`: already applied, nothing written", None
    if s < SCHEMA - 1:
        return 1, f"schema {s} is below 4; the step govkit/receipt-schema-4 lifts it first", None
    root, own = govkit.repo_root(), receipt.get("mode") == "source"
    release = None if own else govkit.read_commit_release(root, receipt.get("gov_commit"))[0]
    kind = "source" if own else "release-tag" if release else "any-commit"
    fields = {"release": release, "install_from": kind,
              "source_remote": "." if own else govkit.derive_public_remote(root),
              "superseded": receipt.get("superseded", []), "deprecations": receipt.get("deprecations", []),
              "prior_commit": receipt.get("prior_commit"), "python_floor": govkit.read_floor_text(root)}
    receipt["schema"] = max(s, SCHEMA)
    govkit.set_receipt_fields(receipt, fields)
    return 0, f"schema {s} -> {receipt['schema']}, install_from {kind}, release {release or 'none'}", receipt


def derive_later_steps(receipt: dict) -> list[str]:
    """The ids `receipt` records applied that this down has to wait for, by gov's declared order alone: a step declared after this one,
    or an id that gov neither declares nor retired. A row's place in `steps` says nothing, since `set_step_state` moves a row to the
    end each time it writes it, so a step declared before this one stands after it once a kit was added later. An id that a
    `[[retired]]` row names holds nothing: `derive_reverse_steps` has settled whether its down is owed before any down runs."""
    applied = [str(r.get("id")) for r in receipt.get("steps") or [] if isinstance(r, dict) and r.get("state") == "applied"]
    if not applied:
        return []
    root = govkit.repo_root()
    order = [r.id for r in steps.read_steps(root, None, steps.resolve_landed_ref(root) or "")]
    passed = {STEP_ID, *(order[:order.index(STEP_ID)] if STEP_ID in order else ())}
    passed |= {r.id for r in steps.read_retired(root, None, None)}
    return [i for i in applied if i not in passed]


def cmd_down(receipt: dict):
    """(exit code, message, the receipt to write or None)."""
    s = receipt.get("schema", 1)
    held = [k for k in FIELDS if k in receipt]
    if s < SCHEMA and not held:
        return 0, f"schema {s} without the fields: nothing to take out", None
    if s > SCHEMA:
        return 1, f"schema {s} is a later step's; run its down first", None
    later = derive_later_steps(receipt)
    if later:
        return 1, f"`steps` holds applied row(s) of what is declared after this step, {', '.join(later)}; run their downs first", None
    own = receipt.get("mode") == "source"
    receipt["schema"] = min(s, SCHEMA - 1)
    out = {}
    for k, v in receipt.items():
        if k not in FIELDS:
            out[k] = v
        if k == ("mode" if own else "schema") and "gov_source" not in receipt:
            out["gov_source"] = "." if own else str(govkit.repo_root())
    return 0, f"schema {s} -> {out['schema']}, the fields taken out and `gov_source` back", out


def cmd_witness(receipt: dict):
    """(exit code, message, None): applied at schema 5 or above with a valid `install_from`."""
    ok = test_applied(receipt)
    return (0 if ok else 1), (f"schema {receipt.get('schema', 1)!r}, install_from {receipt.get('install_from')!r}: "
                              + ("applied" if ok else "not applied")), None


def main(argv: list[str]) -> int:
    """The program's line: a verb over a target's receipt, or one case; its exit."""
    if len(argv) == 3 and argv[:2] == ["--fixture", "--case"] and argv[2] in (*CASES, ENV_CASE):
        return run_env_grading() if argv[2] == ENV_CASE else run_fixture(argv[2])
    verbs = {"up": cmd_up, "down": cmd_down, "witness": cmd_witness}
    if len(argv) != 2 or argv[0] not in verbs:
        sys.stderr.write("usage: python receipt_schema_5.py up|down|witness <target> | "
                         f"--fixture --case {'|'.join((*CASES, ENV_CASE))}\n")
        return 2
    path = pathlib.Path(argv[1]).resolve() / RECEIPT
    try:
        receipt = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(receipt, dict):
            raise ValueError("it is not an object")
        s = receipt.get("schema", 1)
        if not isinstance(s, int) or isinstance(s, bool):
            raise ValueError(f"its schema {s!r} is not a number")
        code, msg, out = verbs[argv[0]](receipt)
    except (OSError, ValueError, LookupError, steps.Refusal) as e:
        code, msg, out = 1, str(e), None
    if out is not None:
        steps.write_atomic(path, json.dumps(out, indent=2) + "\n")
    (sys.stdout if code == 0 else sys.stderr).write(
        f"receipt-schema-5: {argv[0]} " + ("" if code == 0 else "refused ") + f"· {path.as_posix()} · {msg}\n")
    return code


# ------------------------------------------------------------------------------------------------- the cases
#: The two schema steps' rows, in the order a scratch gov declares them.
SCHEMA_STEPS = ("govkit/receipt-schema-4", STEP_ID)
CASE_DEPLOY = f'gov_source = "local"\nprefix = "{steps.FIXTURE_PREFIX}"\nkits = [%s]\n'
CASE_KIT = 'id = "%s"\nhome = "%s"\n\n[[files]]\ninclude = "**"\nrole = "engine"\n\n[adopt]\nargv = []\nmutates_index = false\n'
#: The release tags a case cuts in its scratch gov, the older first, and the policy text that takes a release alone.
CASE_TAGS = ("gov/v2026-01-02.1", "gov/v2026-01-03.1")
CASE_RELEASE_ONLY = 'install.from = "release-tag"\n'
#: `check_install_from`'s refusal, whole: the eight characters of the commit asked for, then the newest release.
CASE_REFUSAL = ('install.from is release-tag for this target, and gov commit %s is no release. The newest is %s. Where the command '
                'names --to, name a release there; where it names none, check one out in the gov checkout. Or set install.from = '
                '"any-commit" in the target\'s .governance/policy.toml and commit it. A test harness sets '
                'GOVKIT_INSTALL_FROM=any-commit for the runs it spawns. Nothing was installed')
#: `derive_public_remote`'s line, whole, for an address that still holds a credential once its own userinfo is taken out.
CASE_SURVIVED = ('source_remote — not recorded · a credential in the address of origin could not be taken out: give that remote '
                 'an address that holds none')
#: The variable a harness answers `install.from` by, and the case that reads every other for a child that inherited it.
CASE_OVERRIDE, ENV_CASE = "GOVKIT_INSTALL_FROM", "env-grading"
#: A gate runner of the target's own that leaves `CASE_MARK` behind when it runs, so a baseline that ran is seen.
CASE_MARK = "baseline-ran"
CASE_RUNNER = ('\n[gate_runner]\nkind = "manifest"\nfile = "legs.json"\ngrammar = "json-array"\ndedupe_key = "name"\n'
               f'command = ["git", "config", "--file", "{CASE_MARK}", "case.ran", "yes"]\nrun_all_env = "CASE_ALL"\n'
               'observed_ran = ["ok    {name}"]\nobserved_failed = ["FAIL  {name}"]\n')
#: An entry no target receives, as gov's registry marks its own two.
CASE_OWN_KIT = ('id = "%s"\nhome = "%s"\ninstallable = false\nwhy_not_installable = "gov\'s own"\n\n'
                '[[files]]\ninclude = "**"\nrole = "project-owned"\n\n[adopt]\nargv = []\nmutates_index = false\n')


class CaseWorld:
    """A scratch gov at `gov` and its targets under `tmp`, run by copies of this checkout's own engine. `said` is what
    each observation read, printed by `run_fixture` and graded by the suite. `told` is the override a case means the child it
    starts next to hold, None for none, and `build_watched_world` compares it with what that child was handed."""

    def __init__(self, tmp: pathlib.Path):
        self.tmp, self.gov, self.said, self.err = tmp, tmp / "gov", [], ""
        self.told = None
        self.env = steps.build_fixture_env(GOVKIT_NO_REMOTE_PROBE="1")
        self.env.pop("GOVKIT_INSTALL_FROM")  # a case reads the target's own `install.from`, or says the variable to `run`
        self.tools = self.gov / steps.FIXTURE_PREFIX
        self.kit = self.tools / govkit.GOVKIT_DIR.name

    def check(self, what: str, ok: bool, seen="") -> None:
        """Keep the observation `what`, whether it held, and what was read."""
        self.said.append((what, bool(ok), str(seen)))

    def build_gov(self, kits=("demo",), rows=()) -> str:
        """The gov at one commit, its sha: this engine and the siblings it reads, a kit per `kits` holding `one.txt`, the
        engine and the lib directory as entries no target receives, and `rows`, the step rows declared."""
        def write(rel: str, text: str) -> None:
            (self.gov / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.gov / rel).write_text(text, encoding="utf-8", newline="\n")

        steps.load_fixture_target().build_scratch_gov(self.gov)
        for home, anchor, names in (("govkit", "govkit.py", ("*.py", "adopters.toml", "steps/receipt_schema_*.py")),
                                    ("lib", "python_floor.py", ("*.py", "python-floor.txt")),
                                    ("run-gates", "receipt_fields.py", ("receipt_fields.py",)),
                                    ("policy", "policy.py", ("*.py", "*.toml", "*.txt")),
                                    ("process-monitor", "census.py", ("census.py",))):
            src = govkit.resolve_kit_dir(home, anchor, govkit.GOVKIT_DIR)
            for f in (f for pattern in names for f in src.glob(pattern)):
                if f.name not in ("selftest.py", "check_policy.py"):
                    write(f"{steps.FIXTURE_PREFIX}/{src.name}/{f.relative_to(src).as_posix()}", f.read_text(encoding="utf-8"))
        own = [self.kit.name, govkit.resolve_kit_dir("lib", "python_floor.py", govkit.GOVKIT_DIR).name]
        reg = ('[surface]\nglobs = ["{prefix}/*"]\n\n[selection]\ndefault = [%s]\n' % ", ".join(f'"{k}"' for k in kits)
               + "".join(f'\n[[entry]]\nid = "{k}"\ndescriptor = "{{prefix}}/{k}/kit.toml"\n'
                         + ("installable = false\n" if k in own else "") for k in (*own, *kits)))
        write(f"{steps.FIXTURE_PREFIX}/{self.kit.name}/{steps.REGISTRY_FILE}", reg)
        for k in own:
            write(f"{steps.FIXTURE_PREFIX}/{k}/kit.toml", CASE_OWN_KIT % (k, k))
        for k in kits:
            write(f"{steps.FIXTURE_PREFIX}/{k}/kit.toml", CASE_KIT % (k, k))
            write(f"{steps.FIXTURE_PREFIX}/{k}/one.txt", f"{k} v1\n")
        self.write_steps(rows)
        return self.write_commit("A")

    def write_steps(self, ids) -> None:
        """The scratch gov's steps file: the rows of `ids`, as this checkout spells them."""
        text = (govkit.GOVKIT_DIR / steps.STEPS_FILE).read_text(encoding="utf-8")
        blocks = {b.split('"', 2)[1]: "[[upgrade]]" + b.split("\n\n")[0] + "\n" for b in text.split("\n[[upgrade]]")[1:]}
        (self.kit / steps.STEPS_FILE).write_text("\n".join(blocks[i] for i in ids), encoding="utf-8", newline="\n")

    def write_commit(self, name: str) -> str:
        """The scratch gov's whole tree committed as `name`; its sha."""
        steps.run_fixture_git(self.gov, "add", "-A")
        steps.run_fixture_git(self.gov, "commit", "-qm", name)
        return steps.run_fixture_git(self.gov, "rev-parse", "HEAD")

    def build_target(self, name: str, kits=("demo",), policy: str | None = None) -> pathlib.Path:
        """A scratch target selecting `kits`, `policy` the text of its committed policy file."""
        return steps.load_fixture_target().build_target(
            self.tmp, CASE_DEPLOY % ", ".join(f'"{k}"' for k in kits), name,
            {".governance/policy.toml": policy} if policy else None)

    def run(self, *args: str, **put: str) -> tuple[int, str]:
        """The scratch gov's own `govkit.py` over `args`, `put` set in its environment: (exit, what it printed)."""
        self.told = put.get(CASE_OVERRIDE)
        try:
            return steps.run_fixture_govkit(self.gov, {**self.env, **put}, *args)
        finally:
            self.told = None

    def run_step(self, verb: str, target: pathlib.Path) -> int:
        """The scratch gov's own copy of this step, spawned as the walk spawns it; its exit, its stderr kept in `err`
        after the receipt's path."""
        p = subprocess.run([sys.executable, "-I", str(self.kit / "steps" / pathlib.Path(__file__).name), verb,
                            target.as_posix()], capture_output=True, env=self.env, cwd=str(self.gov))
        self.err = p.stderr.decode("utf-8", "replace").strip().partition(f"{RECEIPT} · ")[2]
        return p.returncode

    def write_target_commit(self, t: pathlib.Path) -> None:
        """`t`'s whole tree committed, as an adopter commits what a run left."""
        steps.run_fixture_git(t, "add", "-A")
        steps.run_fixture_git(t, "commit", "-qm", "as the run left it")


@contextlib.contextmanager
def build_watched_world(tmp: pathlib.Path):
    """A `CaseWorld` over `tmp`, `CASE_OVERRIDE` assigned in this process and each process it starts read, both put back after.
    The world's last observation is that each child was handed what the case told it and nothing else, by its own environment
    or, given none, by this process's (DEPL-dShippedRelease-121 S1, S3).

    Git reads no such variable, so a git child is not graded, and a live hook in a scratch repository, which git would hand
    its own environment, fails the case instead. WHAT IT DOES NOT SEE: a grandchild, which has what its parent was handed; a
    process started otherwise than by `subprocess`; and a call of the check inside this process."""
    held, popen, seen = os.environ.get(CASE_OVERRIDE), subprocess.Popen, []

    class CaseSpawn(popen):
        """`subprocess.Popen`, keeping in `seen` what it runs, the override it is handed, and the one the case told it."""

        def __init__(self, args, *rest, **kw):
            argv = [os.fsdecode(a) for a in ([args] if isinstance(args, (str, bytes, os.PathLike)) else args)]
            if pathlib.PurePath(argv[0]).stem.lower() != "git":
                env = os.environ if kw.get("env") is None else kw["env"]
                seen.append((" ".join(pathlib.PurePath(a).name for a in argv[1:4])[:80], env.get(CASE_OVERRIDE), w.told))
            super().__init__(args, *rest, **kw)

    os.environ[CASE_OVERRIDE] = "any-commit"
    try:
        w = CaseWorld(tmp)
        subprocess.Popen = CaseSpawn
        yield w
    finally:
        subprocess.Popen = popen
        os.environ.pop(CASE_OVERRIDE, None)
        if held is not None:
            os.environ[CASE_OVERRIDE] = held
    wrong = [f"`{ran}` was handed {got!r}, and the case told it {told!r}" for ran, got, told in seen if got != told]
    wrong += [f"{f.relative_to(tmp).as_posix()} is a live hook" for f in tmp.rglob(f"{steps.load_fixture_target().GIT_HOOKS_DIR}/*")
              if f.is_file() and f.suffix != ".sample"]
    w.check(f"no child inherited {CASE_OVERRIDE}, and one was started", seen and not wrong,
            "; ".join(dict.fromkeys(wrong)) if seen else "no child was started")


def read_receipt(t: pathlib.Path) -> dict:
    """The receipt at `t`, parsed."""
    return json.loads((t / RECEIPT).read_text(encoding="utf-8"))


def read_tree(t: pathlib.Path) -> dict[str, bytes | str | None]:
    """All a run could leave in `t`: what `git status --porcelain` prints, then every path outside `.git` with its bytes, a
    directory's being None. The status alone shows no empty directory and no ignored file."""
    held = {f.relative_to(t).as_posix(): f.read_bytes() if f.is_file() else None
            for f in t.rglob("*") if ".git" not in f.relative_to(t).parts}
    return {"git status": steps.run_fixture_git(t, "status", "--porcelain", "--untracked-files=all"), **held}


def write_receipt(t: pathlib.Path, receipt: dict) -> bytes:
    """Plant `receipt` at `t` as govkit serializes one; its bytes."""
    (t / RECEIPT).parent.mkdir(exist_ok=True)
    (t / RECEIPT).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    return (t / RECEIPT).read_bytes()


def build_old_receipt(gov: pathlib.Path, commit: str, rows=(), **over) -> dict:
    """A schema-4 receipt in the key order `apply` wrote before this step was declared, installed by `gov` at `commit`."""
    return {"schema": 4, "gov_source": str(gov), "gov_commit": commit, "prefix": steps.FIXTURE_PREFIX, "kits": ["demo"], "files": [],
            "orders": [], "baseline": {}, "after": {}, "hook_block": {"state": "none"},
            "gate_runner": {"kind": "none", "file": None, "emitted": [], "legs_withheld": False}, "attestations": [],
            "steps": [{"id": i, "introduced": None, "state": "applied"} for i in rows], **over}


def test_shape(receipt: dict) -> bool:
    """Whether `receipt` holds the seven fields, no `gov_source`, and `steps` as its last key."""
    return (receipt.get("schema") == SCHEMA and all(k in receipt for k in FIELDS) and "gov_source" not in receipt
            and list(receipt)[-1] == "steps")


def run_step_bytes(w: CaseWorld) -> None:
    """AC9 and AC10: the up, its witness and its down over a planted schema-4 receipt, each its own process."""
    sha = w.build_gov(rows=SCHEMA_STEPS)
    t = w.build_target("t")
    was = write_receipt(t, build_old_receipt(w.gov, sha, SCHEMA_STEPS[:1]))
    first = [w.run_step(v, t) for v in ("witness", "up", "witness")]
    up = (t / RECEIPT).read_bytes()
    got = read_receipt(t)
    w.check("up takes schema 4 to 5 and its witness then holds", first == [1, 0, 0] and test_shape(got), (first, list(got)))
    w.check("up records this checkout's commit as any-commit", (got["install_from"], got["release"]) == ("any-commit", None), got)
    w.check("up records the floor gov declares", got["python_floor"] == govkit.read_floor_text(govkit.repo_root()), got["python_floor"])
    w.check("a second up changes no byte", w.run_step("up", t) == 0 and (t / RECEIPT).read_bytes() == up)
    w.check("down restores the schema-4 bytes", w.run_step("down", t) == 0 and (t / RECEIPT).read_bytes() == was)
    w.check("a second up writes what the first wrote", w.run_step("up", t) == 0 and (t / RECEIPT).read_bytes() == up)
    later = {"id": "demo/later", "introduced": None, "state": "applied"}
    own = {"id": STEP_ID, "introduced": None, "state": "applied"}
    owed = "`steps` holds applied row(s) of what is declared after this step, demo/later; run their downs first"
    old = build_old_receipt(w.gov, sha)
    for what, verb, planted, why in (
            ("a later applied step beside this step's own", "down", {**got, "steps": got["steps"] + [own, later]}, owed),
            ("a later applied step with no row of this step's", "down", {**got, "steps": got["steps"] + [later]}, owed),
            ("a later schema", "down", {**got, "schema": 6}, "schema 6 is a later step's; run its down first"),
            ("a schema-3 receipt", "up", {**old, "schema": 3},
             "schema 3 is below 4; the step govkit/receipt-schema-4 lifts it first"),
            ("a schema that is no number", "up", {**old, "schema": "4"}, "its schema '4' is not a number"),
            ("a receipt that is no object", "witness", [], "it is not an object")):
        held = write_receipt(t, planted)
        rc = w.run_step(verb, t)
        w.check(f"{verb} refuses {what} by name, writing nothing",
                (rc, w.err) == (1, why) and (t / RECEIPT).read_bytes() == held, (rc, w.err))


def run_down_order(w: CaseWorld) -> None:
    """The down waits by gov's declared order and never by a row's place in `steps`, which `set_step_state` changes at each write: the
    row of a step declared before this one stands after it once a kit was added later, and that rollback still ends."""
    sha = w.build_gov(rows=SCHEMA_STEPS)
    reg = w.kit / steps.REGISTRY_FILE
    reg.write_text(reg.read_text(encoding="utf-8") + '\n[[retired]]\nid = "demo/gone"\nsuccessor = "none"\nsurfaces = []\n',
                   encoding="utf-8", newline="\n")
    t = w.build_target("t")
    write_receipt(t, build_old_receipt(w.gov, sha, SCHEMA_STEPS[:1]))
    w.check("the up lifts the receipt", w.run_step("up", t) == 0, w.err)
    got = read_receipt(t)
    earlier, own, gone, later = ({"id": i, "introduced": None, "state": "applied"} for i in (*SCHEMA_STEPS, "demo/gone", "demo/later"))
    for what, rows, want in (
            ("a step declared earlier, recorded after this one", [own, earlier], 0),
            ("a retired id recorded after this one", [earlier, own, gone], 0),
            ("a retired id recorded before this one", [gone, earlier, own], 0),
            ("a retired id with no row of this step's", [earlier, gone], 0),
            ("an id gov does not know, recorded after this one", [earlier, own, later], 1),
            ("an id gov does not know, recorded before this one", [later, earlier, own], 1),
            ("such an id that was rolled back", [later | {"state": "rolled-back"}, earlier, own], 0)):
        write_receipt(t, {**got, "steps": rows})
        rc = w.run_step("down", t)
        w.check(f"over {what} the down exits {want}", rc == want and read_receipt(t)["schema"] == (SCHEMA if want else SCHEMA - 1),
                (rc, w.err, read_receipt(t)["schema"]))
    second = '[[upgrade]]\nid = "demo/moves"\n' + "".join(f'{v} = ["python", "{{gov}}/{w.kit.name}/steps/receipt_schema_4.py", "{v}", "{{target}}"]\n'
                                                          for v in ("up", "down", "witness")) + "surfaces = []\nneeds-target = false\n"
    kit = w.tools / "demo" / "kit.toml"
    kit.write_text(kit.read_text(encoding="utf-8") + "\n" + second, encoding="utf-8", newline="\n")
    write_receipt(t, {**got, "steps": [later | {"id": "demo/moves"}, earlier, own]})
    rc = w.run_step("down", t)
    w.check("over a step declared after this one, recorded before it, the down exits 1 naming it", rc == 1 and "demo/moves" in w.err, (rc, w.err))


def run_update_fields(w: CaseWorld) -> None:
    """AC3: a schema-5 receipt moved from A to B through a `[[retired]]` row and an open `[[shim]]` row."""
    sha_a = w.build_gov(kits=("demo", "old"), rows=SCHEMA_STEPS)
    t = w.build_target("t", kits=("demo", "old"))
    rc, out = w.run("apply", "--target", str(t))
    was = read_receipt(t) if rc == 0 else {}
    w.check("the install at A is born at schema 5 with the seven fields", rc == 0 and test_shape(was), out[-600:] if rc else list(was))
    w.check("a first install moved from no commit and carried no kit",
            rc == 0 and (was["prior_commit"], was["superseded"], was["deprecations"]) == (None, [], []), was if rc else "")
    w.write_target_commit(t)
    reg = w.kit / steps.REGISTRY_FILE
    reg.write_text(reg.read_text(encoding="utf-8").replace('default = ["demo", "old"]', 'default = ["demo"]').split(
        '\n[[entry]]\nid = "old"')[0] + '\n[[retired]]\nid = "old"\nsuccessor = "demo"\nsurfaces = []\n', encoding="utf-8", newline="\n")
    steps.run_fixture_git(w.gov, "mv", f"{steps.FIXTURE_PREFIX}/old/one.txt", f"{steps.FIXTURE_PREFIX}/demo/old.sh")
    steps.run_fixture_git(w.gov, "rm", "-q", f"{steps.FIXTURE_PREFIX}/old/kit.toml")
    (w.kit / "shims.toml").write_text(
        '[[shim]]\nid = "demo/old-to-new"\nkind = "command"\nfrom = "{prefix}/demo/old.sh"\nto = "{prefix}/demo/new.sh"\nclosed = false\n\n'
        '[[shim]]\nid = "demo/unlisted"\nkind = "command"\nfrom = "{prefix}/demo/gone.sh"\nto = "{prefix}/demo/new.sh"\nclosed = false\n',
        encoding="utf-8", newline="\n")
    sha_b = w.write_commit("B")
    rc, out = w.run("update", "--target", str(t), "--to", sha_b, "--write")
    got = read_receipt(t)
    w.check("update moves the receipt to B, still at schema 5", rc == 0 and got["gov_commit"] == sha_b and test_shape(got), out[-900:])
    w.check("prior_commit is the commit it moved from", got["prior_commit"] == sha_a, got["prior_commit"])
    w.check("superseded names the retired kit and its successor", got["superseded"] == [{"id": "old", "successor": "demo"}], got["superseded"])
    old = next((f["path"] for f in got["files"] if str(f.get("source")).endswith("/old.sh")), None)
    w.check("deprecations names the open shim whose file this install lists, and no other",
            old and got["deprecations"] == [{"id": "demo/old-to-new", "from": old, "to": f"{steps.FIXTURE_PREFIX}/demo/new.sh"}], got["deprecations"])
    w.write_target_commit(t)
    (w.tools / "demo" / "one.txt").write_text("demo v3\n", encoding="utf-8", newline="\n")
    rc, out = w.run("update", "--target", str(t), "--to", w.write_commit("C"), "--write")
    got = read_receipt(t)
    w.check("the next update keeps the carry on record and moves prior_commit on",
            rc == 0 and got["superseded"] == [{"id": "old", "successor": "demo"}] and got["prior_commit"] == sha_b, out[-600:])


def run_install_from(w: CaseWorld) -> None:
    """AC4: `install.from` over a gov with no tag, at a tag, and past it, each target's policy committed."""
    release_tag, any_commit = 'install.from = "release-tag"\n', 'install.from = "any-commit"\n'
    w.build_gov()
    t = w.build_target("t-none", policy=release_tag)
    rc, out = w.run("apply", "--target", str(t))
    got = read_receipt(t) if rc == 0 else {}
    w.check("no release cut: release-tag installs as any-commit and says so",
            rc == 0 and (got["install_from"], got["release"]) == ("any-commit", None) and "no release cut yet" in out, out[-600:])
    tag = "gov/v2026-01-02.1"
    steps.run_fixture_git(w.gov, "tag", "-a", tag, "-m", "a release")
    t = w.build_target("t-at", policy=any_commit)
    rc, out = w.run("apply", "--target", str(t))
    got = read_receipt(t) if rc == 0 else {}
    w.check("at the tag the release is recorded, under any-commit too", rc == 0 and (got["install_from"], got["release"]) == ("release-tag", tag), out[-600:])
    (w.tools / "demo" / "one.txt").write_text("demo v2\n", encoding="utf-8", newline="\n")
    w.write_commit("past the tag")
    for name, policy, what in (("t-past", release_tag, "past the tag"), ("t-unset", None, "past the tag with the key unset")):
        t = w.build_target(name, policy=policy)
        rc, out = w.run("apply", "--target", str(t))
        left = steps.run_fixture_git(t, "status", "--porcelain", "--untracked-files=all")
        w.check(f"{what}, release-tag refuses naming the tag, writing nothing", rc == 2 and tag in out and not left, (rc, left, out[-400:]))
    t = w.build_target("t-any", policy=any_commit)
    rc, out = w.run("apply", "--target", str(t))
    got = read_receipt(t) if rc == 0 else {}
    w.check("past the tag, any-commit installs with no release", rc == 0 and (got["install_from"], got["release"]) == ("any-commit", None), out[-600:])
    t = w.tmp / "t-unborn"
    steps.load_fixture_target().build_scratch_gov(t)
    (t / ".governance").mkdir()
    (t / ".governance" / "deploy.toml").write_text(CASE_DEPLOY % '"demo"', encoding="utf-8", newline="\n")
    rc, out = w.run("apply", "--target", str(t))
    w.check("a target with no commit reads the catalogue's default, and says it does",
            rc == 2 and tag in out and "this target has no commit yet" in out, (rc, out[-400:]))


def run_tagged_clone(w: CaseWorld) -> None:
    """DEPL-dShippedRelease-61 AC1 and AC2: what a landing's prepared merge is, a clone of a gov that holds a release tag,
    its HEAD one commit past it. The target's committed policy says `release-tag`, so a harness installs by the variable
    alone."""
    w.build_gov()
    tag = "gov/v2026-01-02.1"
    steps.run_fixture_git(w.gov, "tag", "-a", tag, "-m", "a release")
    bare, clone = w.tmp / "origin.git", w.tmp / "clone"
    steps.run_fixture_git(w.tmp, "clone", "-q", "--bare", w.gov.as_posix(), bare.as_posix())
    steps.run_fixture_git(w.tmp, "clone", "-q", bare.as_posix(), clone.as_posix())
    steps.run_fixture_git(clone, "commit", "-q", "--allow-empty", "-m", "a prepared merge, untagged")
    head = steps.run_fixture_git(clone, "rev-parse", "HEAD")
    w.gov = clone
    t = w.build_target("t", policy='install.from = "release-tag"\n')

    def read_left() -> str:
        return steps.run_fixture_git(t, "status", "--porcelain", "--untracked-files=all")

    rc, out = w.run("apply", "--target", str(t))
    left = read_left()
    w.check("with GOVKIT_INSTALL_FROM unset, apply past the tag refuses, naming the tag and the variable, and writes nothing",
            rc == 2 and CASE_REFUSAL % (head[:8], tag) in out and "by GOVKIT_INSTALL_FROM" not in out and not left, (rc, left, out[-900:]))
    tagless = w.tmp / "tagless"
    steps.run_fixture_git(w.tmp, "clone", "-q", "--no-tags", bare.as_posix(), tagless.as_posix())
    w.gov, hub, asked = tagless, steps.run_fixture_git(tagless, "remote"), {"GOVKIT_NO_REMOTE_PROBE": ""}
    rc, out = w.run("apply", "--target", str(t), **asked)
    want = (f"govkit: install.from is release-tag for this target, and this gov checkout holds no release tag though its remote has {tag}: run `git "
            f"fetch {hub} --tags` here, then check that release out or name it by --to. Nothing was installed")
    w.check("DEPL-dShippedRelease-78 AC48: a clone made with no tags refuses, naming the fetch, and writes nothing", rc == 2 and
            want in out.splitlines() and not read_left(), (rc, out[-900:]))
    steps.run_fixture_git(tagless, "remote", "set-url", hub, (w.tmp / "gone.git").as_posix())
    rc, out = w.run("apply", "--target", str(w.build_target("dead", policy=CASE_RELEASE_ONLY)), **asked)
    w.check("DEPL-dShippedRelease-78 S58: and with that remote gone it installs, saying that the list was not verified", rc == 0 and (
        "install.from — whether a release is cut is not verified: this clone holds no release tag and its remote did not answer (exit 128)")
        in out.splitlines(), (rc, out[-900:]))
    w.gov = clone
    rc, out = w.run("apply", "--target", str(t), GOVKIT_INSTALL_FROM="any")
    left = read_left()
    w.check("a value the key does not allow refuses, naming the variable and the values, and writes nothing",
            rc == 2 and "GOVKIT_INSTALL_FROM is set to 'any', and install.from allows release-tag or any-commit: unset the variable, "
            "or set it to one of these. Nothing was installed" in out and not left, (rc, left, out[-600:]))
    rc, out = w.run("apply", "--target", str(t), GOVKIT_INSTALL_FROM="any-commit")
    got = read_receipt(t) if rc == 0 else {}
    w.check("under GOVKIT_INSTALL_FROM=any-commit the same apply installs, says so once, and records any-commit with no release",
            rc == 0 and out.splitlines().count("install.from — any-commit by GOVKIT_INSTALL_FROM") == 1
            and (got["install_from"], got["release"]) == ("any-commit", None), (rc, out[-600:]))


def run_remote_survives(w: CaseWorld) -> None:
    """DEPL-dShippedRelease-99 AC2: `apply` from a gov whose remote holds a second address, its credential inside it, where
    the strip of the first one's userinfo does not reach. The secret is read for in pieces of four characters."""
    w.build_gov()
    secret = "Zq7x" + "Kv9w"  # joined here, so that no scanner of this file reads a userinfo in it
    steps.run_fixture_git(w.gov, "remote", "add", "origin", f"https://example.invalid/g?x=https://{secret}@example.invalid/g")
    t = w.build_target("t")
    rc, out = w.run("apply", "--target", str(t))
    got = read_receipt(t) if rc == 0 else {}
    w.check("a credential the strip leaves in the address: apply exits 0, records a null source_remote and says so in one line",
            rc == 0 and test_shape(got) and got["source_remote"] is None and out.splitlines().count(CASE_SURVIVED) == 1,
            (rc, got.get("source_remote"), out[-900:]))
    tree = read_tree(t)
    held = sorted({k for k, v in (*tree.items(), ("what apply printed", out))
                   if any(secret[i:i + 4] in f"{k}{v}" for i in range(len(secret) - 3))})
    w.check("no file of the target, the receipt among them, and nothing apply printed holds a piece of the secret",
            RECEIPT in tree and out and not held, held)


def run_refused_clean(w: CaseWorld) -> None:
    """DEPL-dShippedRelease-62 AC1: `apply` past a tag, over a target whose own gate runner writes a file when it runs. The
    refusal comes ahead of the lock, the baseline and every landed byte, so the tree is the one the run found."""
    w.build_gov()
    steps.run_fixture_git(w.gov, "tag", "-a", CASE_TAGS[0], "-m", "a release")
    steps.run_fixture_git(w.gov, "commit", "-q", "--allow-empty", "-m", "past the tag")
    head = steps.run_fixture_git(w.gov, "rev-parse", "HEAD")
    t = w.build_target("t", policy=CASE_RELEASE_ONLY)
    with (t / ".governance" / "deploy.toml").open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(CASE_RUNNER)
    w.write_target_commit(t)
    was = read_tree(t)
    rc, out = w.run("apply", "--target", str(t))
    left = sorted({k for k, _held in read_tree(t).items() ^ was.items()})
    w.check("apply past the tag refuses naming the tag, and leaves no file, no directory and nothing staged",
            rc == 2 and CASE_REFUSAL % (head[:8], CASE_TAGS[0]) in out and not left, (rc, left, out[-900:]))
    w.run("apply", "--target", str(t), GOVKIT_INSTALL_FROM="any-commit")
    now = read_tree(t)
    w.check("let through, the same apply runs that baseline and lands files, so the reading above could have seen both",
            CASE_MARK in now and RECEIPT in now and now["git status"], sorted(now))


def build_clean_install(w: CaseWorld) -> pathlib.Path:
    """A target under `CASE_RELEASE_ONLY`, installed from the scratch gov's HEAD and committed, the orders of that run acted
    on: a later run that takes the write lock leaves `.governance/outbox` behind, so `read_tree` sees it."""
    t = w.build_target("t", policy=CASE_RELEASE_ONLY)
    rc, out = w.run("apply", "--target", str(t))
    w.check("the scratch install", rc == 0, out[-600:])
    w.write_target_commit(t)
    steps.run_fixture_git(t, "rm", "-rq", ".governance/outbox")
    steps.run_fixture_git(t, "commit", "-qm", "the orders acted on")
    return t


def write_kit_commit(w: CaseWorld, text: str) -> str:
    """The scratch gov one commit on, its demo kit's file holding `text`; the sha."""
    (w.tools / "demo" / "one.txt").write_text(f"{text}\n", encoding="utf-8", newline="\n")
    return w.write_commit(text)


def write_unwalked(w: CaseWorld, t: pathlib.Path) -> None:
    """`t`'s receipt as gov wrote one before this step was declared, committed."""
    rec = read_receipt(t)
    write_receipt(t, {"schema": 4, "gov_source": str(w.gov), **{k: v for k, v in rec.items() if k not in (*FIELDS, "schema", "steps")},
                      "steps": [{"id": SCHEMA_STEPS[0], "introduced": None, "state": "applied"}]})
    w.write_target_commit(t)


def run_update_untagged(w: CaseWorld) -> None:
    """DEPL-dShippedRelease-62 AC2: an install at one release asked to move to the commit between it and the next, then to
    the next. The checkout stands at the later release, so the answer is of `--to` and never of HEAD."""
    w.build_gov()
    steps.run_fixture_git(w.gov, "tag", "-a", CASE_TAGS[0], "-m", "a release")
    t = build_clean_install(w)
    w.check("the install is at the first release", read_receipt(t)["release"] == CASE_TAGS[0], read_receipt(t)["release"])
    shas = [write_kit_commit(w, text) for text in ("demo v2", "demo v3")]
    steps.run_fixture_git(w.gov, "tag", "-a", CASE_TAGS[1], "-m", "the next release")
    was = read_tree(t)
    for write in ((), ("--write",)):
        rc, out = w.run("update", "--target", str(t), "--to", shas[0], *write)
        left = sorted({k for k, _held in read_tree(t).items() ^ was.items()})
        w.check(f"{' '.join(('update', *write))} to an untagged commit refuses naming the newest tag, and leaves the target as it was",
                rc == 2 and CASE_REFUSAL % (shas[0][:8], CASE_TAGS[1]) in out and not left, (rc, left, out[-900:]))
    rc, out = w.run("update", "--target", str(t), "--to", CASE_TAGS[1])
    w.check("a preview to the next release exits 0 and writes nothing", rc == 0 and read_tree(t) == was, (rc, out[-600:]))
    rc, out = w.run("update", "--target", str(t), "--to", CASE_TAGS[1], "--write")
    got = read_receipt(t)
    w.check("update to the next release moves the install and records the tag", rc == 0
            and (got["gov_commit"], got["install_from"], got["release"]) == (shas[1], "release-tag", CASE_TAGS[1]), (rc, out[-600:]))


def run_adopt_untagged(w: CaseWorld) -> None:
    """DEPL-dShippedRelease-104 AC1: `adopt`, which records an install somebody made by hand, one commit past a release and
    then at it. It asks of the commit `--to` names, a preview too, ahead of the lock whose folder a refusal once left behind."""
    w.build_gov()
    steps.run_fixture_git(w.gov, "tag", "-a", CASE_TAGS[0], "-m", "a release")
    t = w.build_target("t", policy=CASE_RELEASE_ONLY)
    landed = t / steps.FIXTURE_PREFIX / "demo" / "one.txt"
    landed.parent.mkdir(parents=True)
    landed.write_bytes((w.tools / "demo" / "one.txt").read_bytes())
    w.write_target_commit(t)
    head = write_kit_commit(w, "demo v2")
    was = read_tree(t)
    for write in ((), ("--write",)):
        rc, out = w.run("adopt", "--target", str(t), *write)
        left = sorted({k for k, _held in read_tree(t).items() ^ was.items()})
        w.check(f"{' '.join(('adopt', *write))} at an untagged commit refuses naming it and the release, and leaves the target as it was",
                rc == 2 and CASE_REFUSAL % (head[:8], CASE_TAGS[0]) in out and not left, (rc, left, out[-900:]))
    rc, out = w.run("adopt", "--target", str(t), "--to", CASE_TAGS[0])
    w.check("a preview of adopt at the release exits 0 and writes nothing", rc == 0 and read_tree(t) == was, (rc, out[-600:]))
    rc, out = w.run("adopt", "--target", str(t), "--to", CASE_TAGS[0], "--write")
    got = read_receipt(t) if rc == 0 else {}
    w.check("adopt --write at the release, the checkout still past it, records the tag", rc == 0
            and (got["install_from"], got["release"], len(got["files"])) == ("release-tag", CASE_TAGS[0], 1), (rc, out[-600:]))


def run_update_preview(w: CaseWorld) -> None:
    """DEPL-dShippedRelease-104 AC2: three previews of `update` over a planted receipt at a release, one untagged commit
    before it and one after. Each answers as its `--write` would, a rollback's too, and none writes."""
    first = w.build_gov()
    released = write_kit_commit(w, "demo v2")
    steps.run_fixture_git(w.gov, "tag", "-a", CASE_TAGS[0], "-m", "a release")
    head = write_kit_commit(w, "demo v3")
    t = w.build_target("t", policy=CASE_RELEASE_ONLY)
    write_receipt(t, build_old_receipt(w.gov, released))
    w.write_target_commit(t)
    was = read_tree(t)
    for what, to, back in (("a preview to an untagged commit", head, ()),
                           ("a preview of a rollback to an untagged commit", first, ("--rollback",))):
        rc, out = w.run("update", "--target", str(t), "--to", to, *back)
        left = sorted({k for k, _held in read_tree(t).items() ^ was.items()})
        w.check(f"{what} refuses naming it and the release, and leaves the target as it was",
                rc == 2 and CASE_REFUSAL % (to[:8], CASE_TAGS[0]) in out and not left, (rc, left, out[-900:]))
    rc, out = w.run("update", "--target", str(t), "--to", CASE_TAGS[0])
    w.check("a preview to the release exits 0 and writes nothing", rc == 0 and read_tree(t) == was, (rc, out[-600:]))


def run_update_no_to(w: CaseWorld) -> None:
    """DEPL-dShippedRelease-101 AC1: `update` with no `--to`, over an install, a release after it and a HEAD after that. It
    asks of the commit the gov checkout stands at, whatever branch or release is elsewhere, and `--to` alone changes that."""
    w.build_gov()
    t = build_clean_install(w)
    released = write_kit_commit(w, "demo v2")
    steps.run_fixture_git(w.gov, "tag", "-a", CASE_TAGS[0], "-m", "a release")
    head = write_kit_commit(w, "demo v3")
    was = read_tree(t)
    rc, out = w.run("update", "--target", str(t), "--write")
    left = sorted({k for k, _held in read_tree(t).items() ^ was.items()})
    w.check("with no --to, a HEAD past the release refuses naming that HEAD and the release, and leaves the target as it was",
            rc == 2 and CASE_REFUSAL % (head[:8], CASE_TAGS[0]) in out and not left, (rc, left, out[-900:]))
    rc, out = w.run("update", "--target", str(t), "--to", CASE_TAGS[0])
    w.check("with --to at the release, the same HEAD is not asked about", rc == 0 and "install.from" not in out, (rc, out[-600:]))
    steps.run_fixture_git(w.gov, "checkout", "-q", CASE_TAGS[0])
    rc, out = w.run("update", "--target", str(t), "--write")
    got = read_receipt(t)
    w.check("with no --to, a gov checked out at the release installs it, its branch being further on", rc == 0
            and (got["gov_commit"], got["install_from"], got["release"]) == (released, "release-tag", CASE_TAGS[0]), (rc, out[-600:]))


def run_rollback_prior(w: CaseWorld) -> None:
    """DEPL-dShippedRelease-101 AC3: an install moved from an untagged commit to a release, and back. The one untagged commit
    a rollback takes is one this install ran: `prior_commit`, or the receipt's own after a killed `update`. The step's down
    takes `prior_commit` out, so a rollback killed past it resumes by the record it began."""
    first = w.build_gov(rows=SCHEMA_STEPS[:1])
    prior = write_kit_commit(w, "demo v2")
    t = build_clean_install(w)
    write_unwalked(w, t)
    w.write_steps(SCHEMA_STEPS)
    moved = write_kit_commit(w, "demo v3")
    steps.run_fixture_git(w.gov, "tag", "-a", CASE_TAGS[0], "-m", "a release")

    def run_back(to: str) -> tuple[int, str]:
        return w.run("update", "--target", str(t), "--rollback", "--to", to, "--write")

    def test_back() -> bool:
        got = read_receipt(t)
        held = next(f["path"] for f in got["files"] if str(f.get("source")).endswith("/one.txt"))
        return (got["schema"], got["gov_commit"]) == (4, prior) and (t / held).read_bytes() == b"demo v2\n"

    def write_step_state(state: str, failure: str | None = None) -> None:
        rec = read_receipt(t)
        steps.set_step_state(rec, STEP_ID, None, state, failure)
        write_receipt(t, rec)

    was = w.run_step("up", t)
    write_step_state("failed", "interrupted: started 2026-01-02T00:00:00Z, no exit recorded")
    w.write_target_commit(t)
    rc, out = run_back(prior)
    w.check("an update killed in the step's up is taken back, to the untagged commit its receipt still names",
            (was, rc) == (0, 0) and test_back(), (was, rc, out[-900:]))
    w.write_target_commit(t)
    rc, out = w.run("update", "--target", str(t), "--to", CASE_TAGS[0], "--write")
    w.check("the update to the release records the commit it left", rc == 0
            and (read_receipt(t)["gov_commit"], read_receipt(t)["prior_commit"]) == (moved, prior), (rc, out[-900:]))
    w.write_target_commit(t)
    at_release, was = steps.run_fixture_git(t, "rev-parse", "HEAD"), read_tree(t)
    rc, out = run_back(first)
    left = sorted({k for k, _held in read_tree(t).items() ^ was.items()})
    w.check("a rollback to another untagged ancestor refuses naming it and the release, and leaves the target as it was",
            rc == 2 and CASE_REFUSAL % (first[:8], CASE_TAGS[0]) in out and not left, (rc, left, out[-900:]))
    rc, out = run_back(prior)
    w.check("a rollback to prior_commit, untagged, installs it", rc == 0 and test_back(), (rc, out[-900:]))
    steps.run_fixture_git(t, "reset", "-q", "--hard", at_release)
    steps.run_fixture_git(t, "clean", "-fdq")
    was = w.run_step("down", t)
    write_step_state("rolled-back")
    steps.write_rollback_record(t, moved, prior, "2026-01-02T00:00:00Z")
    rc, out = run_back(first)
    w.check("a rollback killed past the step's down holds no prior_commit, and another untagged ancestor still refuses",
            (was, rc) == (0, 2) and "prior_commit" not in read_receipt(t) and CASE_REFUSAL % (first[:8], CASE_TAGS[0]) in out,
            (was, rc, out[-900:]))
    rc, out = run_back(prior)
    w.check("the same rollback run again ends where it was going", rc == 0 and test_back(), (rc, out[-900:]))


def run_source_update(w: CaseWorld) -> None:
    """DEPL-dShippedRelease-62 AC3 and DEPL-dShippedRelease-101 AC2: gov's own `update`, as the lander runs it, one commit past a tag and under a committed
    policy of `release-tag`: source mode returns ahead of the check, so nothing asks the policy."""
    w.build_gov(rows=SCHEMA_STEPS)
    steps.run_fixture_git(w.gov, "tag", "-a", CASE_TAGS[0], "-m", "a release")
    write_own_deploy(w)
    (w.gov / ".governance" / "policy.toml").write_text(CASE_RELEASE_ONLY, encoding="utf-8", newline="\n")
    w.write_commit("past the tag")
    rc, out = w.run("update", "--target", str(w.gov), "--write")
    got = read_receipt(w.gov) if (w.gov / RECEIPT).is_file() else {}
    w.check("gov's own update past the tag exits 0, reads source and never asks install.from",
            rc == 0 and got.get("install_from") == "source" and "install.from" not in out, (rc, out[-600:]))


def run_source_receipt(w: CaseWorld) -> None:
    """AC11: the source-mode receipt gov writes over its own tree the first time."""
    w.build_gov(rows=SCHEMA_STEPS)
    steps.run_fixture_git(w.gov, "remote", "add", "origin", "https://example.invalid/gov.git")
    steps.run_fixture_git(w.gov, "tag", "-a", "gov/v2026-01-02.1", "-m", "a release")
    write_own_deploy(w)
    rc, out = w.run("update", "--target", str(w.gov), "--write")
    got = read_receipt(w.gov) if (w.gov / RECEIPT).is_file() else {}
    w.check("a source receipt reads source, no release and `.`, though a tag and a remote are here", rc == 0 and test_shape(got)
            and (got["install_from"], got["release"], got["source_remote"]) == ("source", None, "."), out[-600:])
    w.check("it passes the integrity read", govkit.load_receipt_fields().check_release_field(got) == "" and got, got.get("install_from"))


def write_own_deploy(w: CaseWorld) -> None:
    """Gov's own deploy file in the scratch gov, which makes it a source-mode target."""
    (w.gov / ".governance").mkdir(exist_ok=True)
    (w.gov / ".governance" / "deploy.toml").write_text((CASE_DEPLOY % '"demo"').replace('"local"', '"."'), encoding="utf-8", newline="\n")


def run_gov_first(w: CaseWorld) -> None:
    """AC15: gov's own schema-4 source receipt, walked by the source-mode `update`, twice."""
    w.build_gov(rows=SCHEMA_STEPS)
    steps.run_fixture_git(w.gov, "remote", "add", "origin", "https://example.invalid/gov.git")
    write_own_deploy(w)
    write_receipt(w.gov, {"schema": 4, "mode": "source", "gov_source": ".", "prefix": steps.FIXTURE_PREFIX, "kits": ["demo"], "files": [],
                          "steps": [{"id": SCHEMA_STEPS[0], "introduced": None, "state": "applied"}]})
    rc, out = w.run("update", "--target", str(w.gov), "--write")
    got, was = read_receipt(w.gov), (w.gov / RECEIPT).read_bytes()
    w.check("the walk applies the step to gov's own receipt, and gov is first",
            rc == 0 and f"step {STEP_ID} · applied" in out and "gov first:" not in out, out[-900:])
    w.check("the receipt reads source and `.`, with no gov_source", test_shape(got)
            and (got["install_from"], got["release"], got["source_remote"]) == ("source", None, "."), got)
    rc, out = w.run("update", "--target", str(w.gov), "--write")
    w.check("a second run leaves its bytes", rc == 0 and (w.gov / RECEIPT).read_bytes() == was, out[-600:])


def run_step_modes(w: CaseWorld) -> None:
    """AC12: `install.steps` over a row that needs the target's code and one that does not."""
    def build_row(sid: str, needs: bool):
        return steps.StepRow(sid, [], [], [], None, [], needs, steps.STEPS_FILE, 1, None)

    rows = [build_row("demo/plain", False), build_row("demo/needs-target", True)]
    for value, want in (("offer", "offer"), ("attended", "attended")):
        t = w.build_target(f"t-{value}", policy=f'install.steps = "{value}"\n')
        w.told = "any-commit"  # the policy reader's child has this process's own environment, and is asked of another key
        got = steps.derive_step_modes(rows, t)
        w.told = None
        w.check(f"under {value} the plain row reads {want} and the needs-target row attended",
                got == {"demo/plain": want, "demo/needs-target": "attended"}, got)


def run_role_pair(w: CaseWorld) -> None:
    """AC13: the acceptance matrix's aged fixture at schema 4 holds none of schema 5's fields."""
    import matrix  # noqa: PLC0415
    w.told = "any-commit"  # the matrix is a harness of its own and says so for its install, whose source nothing here grades
    _g, t = matrix.build_role_pair(w.tmp, "schema-4", schema=4, edits={}, aged_kit=matrix.ROLE_KIT + "\n# aged\n", aged_blobs={})
    got = read_receipt(t)
    w.check("a receipt forced to schema 4 holds no field of schema 5",
            got["schema"] == 4 and not [k for k in FIELDS if k in got], list(got))


def run_walk_fields(w: CaseWorld) -> None:
    """AC16: an adopter at schema 4 walked through the step by `update`, rolled back past it, and walked again. The step
    is declared under an entry the registry marks not installable (DEPL-dShippedRelease-166)."""
    sha_a = w.build_gov(rows=SCHEMA_STEPS[:1])
    t = w.build_target("t")
    rc, out = w.run("apply", "--target", str(t))
    w.check("the scratch install at A", rc == 0, out[-600:])
    write_unwalked(w, t)
    w.write_steps(SCHEMA_STEPS)
    (w.tools / "demo" / "one.txt").write_text("demo v2\n", encoding="utf-8", newline="\n")
    sha_b = w.write_commit("B")
    for turn in ("the first", "the second"):  # up, down and up again: the second walk is the last run
        rc, out = w.run("update", "--target", str(t), "--to", sha_b, "--write")
        got = read_receipt(t)
        w.check(f"{turn} walk applies the step, and what it wrote is on disk after the walk's own record",
                rc == 0 and f"step {STEP_ID} · applied" in out and test_shape(got) and got["prior_commit"] == sha_a, out[-900:])
        if turn == "the second":
            return
        w.write_target_commit(t)
        rc, out = w.run("update", "--target", str(t), "--rollback", "--to", sha_a, "--write")
        got = read_receipt(t)
        w.check("the rollback leaves schema 4 with gov_source back in its place and none of the seven",
                rc == 0 and list(got)[:3] == ["schema", "gov_source", "gov_commit"] and got["schema"] == 4
                and got["gov_source"] == str(w.gov) and not [k for k in FIELDS if k in got] and list(got)[-1] == "steps", (out[-700:], list(got)))
        w.write_target_commit(t)


def run_killed_walk(w: CaseWorld) -> None:
    """A walk killed between the up's write and its own record: the receipt on disk is the up's, the step recorded
    interrupted. The next `update` must end where an unbroken one ends."""
    sha = w.build_gov(rows=SCHEMA_STEPS)
    t = w.build_target("t")
    rec = build_old_receipt(w.gov, sha, SCHEMA_STEPS[:1])
    steps.set_step_state(rec, STEP_ID, None, "failed", "interrupted: started 2026-01-02T00:00:00Z, no exit recorded")
    write_receipt(t, rec)
    rc_up = w.run_step("up", t)
    w.write_target_commit(t)
    rc, out = w.run("update", "--target", str(t), "--write")
    got = read_receipt(t)
    own = next((r for r in got.get("steps") or [] if r["id"] == STEP_ID), {})
    w.check("the next run passes the step by its witness and keeps what the killed up wrote",
            (rc_up, rc) == (0, 0) and test_shape(got) and own.get("state") == "applied" and "via" not in own, out[-900:])


CASES = {"step-bytes": run_step_bytes, "down-order": run_down_order, "update-fields": run_update_fields, "install-from": run_install_from,
         "tagged-clone": run_tagged_clone, "remote-survives": run_remote_survives, "refused-clean": run_refused_clean,
         "update-untagged": run_update_untagged, "adopt-untagged": run_adopt_untagged, "update-preview": run_update_preview,
         "update-no-to": run_update_no_to, "rollback-prior": run_rollback_prior, "source-update": run_source_update, "source-receipt": run_source_receipt, "gov-first": run_gov_first, "step-modes": run_step_modes,
         "role-pair": run_role_pair, "walk-fields": run_walk_fields, "killed-walk": run_killed_walk}


def run_case(name: str) -> list[tuple[str, bool, str]]:
    """The observations of the case `name`, each (what, whether it held, what was read), in a scratch world of its own, the
    last of them `build_watched_world`'s."""
    with steps.build_scratch_dir(prefix="gk-rs5-") as td:
        with build_watched_world(pathlib.Path(td).resolve()) as w:
            CASES[name](w)
        return w.said


def run_fixture(name: str) -> int:
    """`--fixture --case <name>`: one line per observation; exit 1 where one missed or the case made none of its own."""
    said = run_case(name)
    for what, ok, seen in said:
        print(f"receipt-schema-5: {name} · {'ok' if ok else 'FAILED'} · {what}" + ("" if ok else f" · {seen}"))
    return 0 if len(said) > 1 and all(ok for _what, ok, _seen in said) else 1


def run_env_grading() -> int:
    """`--fixture --case env-grading`: every case run whole, one line apiece for its last observation; exit 1 at the first that
    missed it. It is no row of `CASES`, since whoever runs them all reads that observation of each already."""
    for name in CASES:
        what, ok, seen = run_case(name)[-1]
        print(f"receipt-schema-5: {ENV_CASE} · {'ok' if ok else 'FAILED'} · {name} · {what}" + ("" if ok else f" · {seen}"), flush=True)
        if not ok:
            return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))
