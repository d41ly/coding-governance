#!/usr/bin/env python3
"""replay.py — one trailer edit replayed over a branch, every tree kept, and the records remapped
(TOOL-dEarlyRed-7).

    python replay.py --base <rev> --commit <rev> --trailer-from <line> --trailer-to <line> [--body <line>] --map <path>
    python replay.py --plan --base <rev> --commit <rev> --trailer-from <line> --trailer-to <line> [--body <line>]
    python replay.py --fixture

The verb rewrites `<base>..HEAD` from `--commit` on. The target's trailer block, its message's last
paragraph, has its `--trailer-from` line replaced by `--trailer-to`; `--body` inserts one line and a
blank line before that block. Every later commit keeps its tree, author, committer and message, its
parents mapped and each commit hash its message cites remapped by the prefix rule `set_hashes` states.
The branch moves over its old value, the old head kept at `refs/heads/backup/<branch>-pre-replay`,
and every tracked text file under the memory root is remapped by the same rule unless a frozen class
of `FROZEN_CLASSES` holds it. `--plan` refuses as the verb does, prints what it would write, and writes
no object, ref or file. Nothing is pushed and nothing is committed: the caller commits the remap.

The rewrite and the rule are dFreeFlow's replay program's, byte for byte
(`memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-replay.py`). Every git read goes
through the kit's pinned runner, `commit_trailers.run_git`, so a replace ref or a graft cannot change
what is rewritten.

Exit 0 written, 1 a rewrite whose new head's tree differs or a ref update git refused, 2 a refusal:
one `replay: REFUSED — <why>` line on stderr, before any object is written and any ref moves.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(os.path.abspath(__file__)).parent))

from commit_trailers import build_scratch_dir, run_git  # noqa: E402 - the kit's pinned runner

SAY = "replay"
#: The frozen classes, matched first-match on a path under the memory root: a record whose text is
#: pinned elsewhere keeps its old hashes, reachable from the backup branch.
FROZEN_CLASSES = (
    ("spec", "builds/*/spec/**"),           # a spec's text moves only with a rev and a revision-log line
    ("prompts", "builds/*/prompts/**"),     # a handoff, brief or fold is handed to an agent, pinned by its hash
    ("acceptance", "builds/*/build/*-acceptance-*"),  # a ledger answers a criterion at a recorded sha
)
#: A hex token of 7 to 40 characters touching no alphanumeric: dFreeFlow's rule.
HEX = re.compile(r"(?<![0-9A-Za-z])[0-9a-f]{7,40}(?![0-9A-Za-z])")
CONF_BASENAME = ".unattended.conf"
CONF_KEY = re.compile(r"^(?:export\s+)?MEMORY_ROOT=(.*)$")


class ReplayRefused(Exception):
    """A refusal: the verb writes no object and moves no ref."""


def build_glob_re(glob: str):
    """`**` any run of characters, `*` any run but `/`, every other character itself; matched whole."""
    out = []
    for part in re.split(r"(\*\*|\*)", glob):
        out.append(".*" if part == "**" else "[^/]*" if part == "*" else re.escape(part))
    return re.compile("".join(out))


FROZEN_RES = tuple((name, build_glob_re(glob)) for name, glob in FROZEN_CLASSES)


def derive_frozen_class(rel: str):
    """The first frozen class whose glob matches `rel`, a path under the memory root, else None."""
    return next((name for name, rx in FROZEN_RES if rx.fullmatch(rel)), None)


def read_memory_root(top: pathlib.Path) -> str:
    """`MEMORY_ROOT` from `.unattended.conf` at the top, read as gate-guard reads it: the last
    assignment, a trailing comment and quotes dropped; `memory`, the kit's default, where neither the
    conf nor the key is. A value that could leave the repository, or names its top, is a refusal."""
    value = "memory"
    try:
        text = (top / CONF_BASENAME).read_text(encoding="utf-8")
    except OSError:
        return value
    for line in text.splitlines():
        m = CONF_KEY.match(line)
        if m:
            value = re.sub(r"\s+#.*$", "", m[1]).strip().strip("\"'")
    parts = [p for p in re.split(r"[\\/]", value) if p not in ("", ".")]
    if not parts or ".." in parts or re.match(r"[\\/]|[A-Za-z]:", value):
        raise ReplayRefused(f"{CONF_BASENAME} names MEMORY_ROOT '{value}', which is no directory below the repository's top")
    return "/".join(parts)


def set_hashes(text: str, mapping: dict, hits: list | None = None) -> str:
    """Each hex token that prefixes exactly one rewritten commit becomes the same-length prefix of its
    new hash; `hits`, when given, collects each token so changed."""
    def derive_hash(m):
        t = m.group(0)
        found = [o for o in mapping if o.startswith(t)]
        if len(found) != 1:
            return t
        if hits is not None:
            hits.append(t)
        return mapping[found[0]][:len(t)]
    return HEX.sub(derive_hash, text)


def read_text(top, argv) -> str:
    return run_git(top, argv).decode("utf-8").strip()


def read_range(top: pathlib.Path, base: str, commit: str, trailer_from: str) -> dict:
    """The refusals, then the walk: `{branch, head, target, commits: [(sha, raw), ...]}`, the commits
    of `<base>..HEAD` from the target on in `--reverse --topo-order`, each raw object decoded as UTF-8.
    Raises ReplayRefused naming the first cause; reads only."""
    dirty = run_git(top, ["status", "--porcelain", "--untracked-files=no"]).decode("utf-8", "replace").splitlines()
    if dirty:
        more = f" and {len(dirty) - 1} more" if len(dirty) > 1 else ""
        raise ReplayRefused(f"the tracked tree is dirty: '{dirty[0]}'{more}; commit or restore it first")
    try:
        ref = read_text(top, ["symbolic-ref", "-q", "HEAD"])
    except OSError:
        raise ReplayRefused("HEAD is detached; check out the branch to rewrite") from None
    if not ref.startswith("refs/heads/"):
        raise ReplayRefused(f"HEAD names {ref}, which is no branch")
    branch = ref[len("refs/heads/"):]
    try:
        head = read_text(top, ["rev-parse", "--verify", "HEAD^{commit}"])
        base_sha = read_text(top, ["rev-parse", "--verify", "--end-of-options", base + "^{commit}"])
        target = read_text(top, ["rev-parse", "--verify", "--end-of-options", commit + "^{commit}"])
    except OSError as exc:
        raise ReplayRefused(f"a revision does not resolve: {exc}") from None
    walk = read_text(top, ["rev-list", "--reverse", "--topo-order", f"{base_sha}..{head}"]).split()
    if target not in walk:
        raise ReplayRefused(f"--commit {commit} ({target[:12]}) is not in {base}..HEAD")
    commits = []
    for sha in walk[walk.index(target):]:
        try:
            raw = run_git(top, ["cat-file", "commit", sha]).decode("utf-8")
        except UnicodeDecodeError:
            raise ReplayRefused(f"commit {sha[:12]} is not UTF-8, so a rewrite cannot keep its bytes") from None
        hdr = raw.partition("\n\n")[0].split("\n")
        if any(line.startswith("gpgsig") for line in hdr):
            raise ReplayRefused(f"commit {sha[:12]} is signed, and a rewrite cannot keep its signature")
        enc = next((line[len("encoding "):] for line in hdr if line.startswith("encoding ")), None)
        if enc is not None and enc.strip().lower() not in ("utf-8", "utf8"):
            raise ReplayRefused(f"commit {sha[:12]} declares encoding {enc.strip()}, which a rewrite cannot keep")
        commits.append((sha, raw))
    msg = commits[0][1].partition("\n\n")[2]
    start = read_block_start(msg)
    if start is None or trailer_from not in msg[start:].split("\n"):
        raise ReplayRefused(f"the trailer block of {target[:12]} holds no line '{trailer_from}'")
    backup = f"refs/heads/backup/{branch}-pre-replay"
    try:
        run_git(top, ["show-ref", "--verify", "--quiet", backup])
    except OSError:
        pass
    else:
        raise ReplayRefused(f"{backup} already exists; remove it or keep it, the verb will not overwrite it")
    return {"branch": branch, "head": head, "target": target, "commits": commits, "backup": backup}


def read_block_start(msg: str):
    """The offset of a message's last paragraph, its trailer block, or None where it has one paragraph."""
    cut = msg.rstrip("\n").rfind("\n\n")
    return None if cut < 0 else cut + 2


def write_rewrite(top, rng: dict, trailer_from: str, trailer_to: str, body, write: bool = True) -> dict:
    """The rewrite: `{old: new}` in walk order, one `<old12> <new12> <subject>` line per commit. Each
    object is written with `hash-object -t commit -w`, or hashed and not written under `write=False`."""
    mapping: dict = {}
    for i, (old, raw) in enumerate(rng["commits"]):
        hdr, _, msg = raw.partition("\n\n")
        if i == 0:
            start = read_block_start(msg)
            lines = msg[start:].split("\n")
            lines[lines.index(trailer_from)] = trailer_to
            msg = msg[:start] + (body + "\n\n" if body else "") + "\n".join(lines)
        hdr = "\n".join(("parent " + mapping.get(ln[7:], ln[7:])) if ln.startswith("parent ") else ln
                        for ln in hdr.split("\n"))
        subject = msg.split("\n", 1)[0][:70]
        msg = set_hashes(msg, mapping)
        argv = ["hash-object", "-t", "commit", *(["-w"] if write else []), "--stdin"]
        mapping[old] = run_git(top, argv, stdin=(hdr + "\n\n" + msg).encode("utf-8")).decode().strip()
        print(old[:12], mapping[old][:12], subject)
    return mapping


def set_branch(top, rng: dict, new: str) -> None:
    """The backup ref at the old head, then the branch moved to `new` only over its old value."""
    old, ref = rng["head"], f"refs/heads/{rng['branch']}"
    run_git(top, ["update-ref", rng["backup"], old])
    try:
        run_git(top, ["update-ref", ref, new, old])
    except OSError:
        run_git(top, ["update-ref", "-d", rng["backup"], old])
        raise


def write_remap(top: pathlib.Path, mapping: dict, root: str, write: bool = True) -> tuple:
    """Every tracked file under the memory root that reads as UTF-8 and holds no NUL byte, remapped by
    `set_hashes` unless a frozen class holds it; `(remapped, frozen)` counts."""
    remapped = frozen = 0
    names = run_git(top, ["ls-files", "-z", "--", root + "/"]).decode("utf-8").split("\0")
    for rel in filter(None, names):
        path = top / rel
        if path.is_symlink():
            continue
        try:
            data = path.read_bytes()
            text = data.decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if b"\0" in data:
            continue
        hits: list = []
        new = set_hashes(text, mapping, hits)
        if new == text:
            continue
        cls = derive_frozen_class(rel[len(root) + 1:])
        if cls:
            frozen += 1
            print(f"frozen {cls} {rel} · {len(hits)} stale citation(s)")
            continue
        if write:
            path.write_bytes(new.encode("utf-8"))
        remapped += 1
        print(f"{'remapped' if write else 'would remap'} {rel}")
    return remapped, frozen


def run_replay(args) -> int:
    for name in ("trailer_from", "trailer_to", "body"):
        value = getattr(args, name)
        if value is not None and ("\n" in value or "\r" in value or not value.strip()):
            raise ReplayRefused(f"--{name.replace('_', '-')} must be one non-blank line")
    if not args.plan and not args.map:
        raise ReplayRefused("--map <path> is required, where the {old: new} map is written")
    try:
        top = pathlib.Path(read_text(pathlib.Path.cwd(), ["rev-parse", "--show-toplevel"]))
    except OSError:
        raise ReplayRefused("not inside a git work tree") from None
    root = read_memory_root(top)
    rng = read_range(top, args.base, args.commit, args.trailer_from)
    if args.plan:
        print(f"{SAY}: PLAN {len(rng['commits'])} commit(s) of {args.base}..HEAD from {rng['target'][:12]} on "
              f"· frozen classes {' '.join(f'{n}={g}' for n, g in FROZEN_CLASSES)}")
    mapping = write_rewrite(top, rng, args.trailer_from, args.trailer_to, args.body, write=not args.plan)
    new = mapping[rng["head"]]
    if args.plan:
        print(f"{SAY}: PLAN OLD {rng['head']} NEW {new} · backup {rng['backup']} · nothing written")
        remapped, frozen = write_remap(top, mapping, root, write=False)
        print(f"{SAY}: PLAN would remap {remapped} file(s) under {root}/ and leave {frozen} frozen file(s)")
        return 0
    old_tree = read_text(top, ["rev-parse", "--verify", rng["head"] + "^{tree}"])
    new_tree = read_text(top, ["rev-parse", "--verify", new + "^{tree}"])
    if old_tree != new_tree:
        print(f"{SAY}: FAILED — the new head's tree {new_tree[:12]} is not the old head's {old_tree[:12]}; "
              "no ref moved", file=sys.stderr)
        return 1
    with open(args.map, "w", encoding="utf-8") as fh:
        json.dump(mapping, fh, indent=1)
    set_branch(top, rng, new)
    print(f"{SAY}: OLD {rng['head']} NEW {new} · backup {rng['backup']}")
    remapped, frozen = write_remap(top, mapping, root)
    print(f"{SAY}: remapped {remapped} file(s) under {root}/ · frozen {frozen} file(s) keep their stale citations")
    return 0


# ---- --fixture: a scratch repository, each refusal staged, then one rewrite -------------------------

FX_ID = ["-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "-c", "commit.gpgsign=false",
         "-c", "i18n.commitEncoding=UTF-8"]
FX_TRAILER = "Red-fix: fx leg (a detail)"


def build_fixture_repo(top: pathlib.Path) -> dict:
    """`{repo, base, target, head}`: a base commit, the target carrying `FX_TRAILER`, and a later commit
    whose message, a record, a spec and a file outside the memory root cite the target."""
    repo = top / "r"
    (top / "nohooks").mkdir()
    run_git(top, ["init", "-q", "--template=", str(repo)])
    for key, value in (("core.autocrlf", "false"), ("core.hooksPath", str(top / "nohooks"))):
        run_git(repo, ["config", key, value])

    def write_commit(msg, files):
        for rel, text in files.items():
            (repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (repo / rel).write_bytes(text.encode("utf-8"))
        run_git(repo, ["add", "-A"])
        run_git(repo, [*FX_ID, "commit", "-q", "--no-verify", "-m", msg])
        return read_text(repo, ["rev-parse", "HEAD"])

    base = write_commit("base", {CONF_BASENAME: "MEMORY_ROOT=records  # the fixture's root\n", "records/note.md": "base\n"})
    target = write_commit(f"fix: the target\n\nPass: none\n{FX_TRAILER}\n", {"records/note.md": "one\n"})
    head = write_commit(f"records: cite {target[:9]}\n\nPass: none\n", {
        "records/log.md": f"fixed at {target[:7]}, in full {target}\n",
        "records/builds/tFx/spec/one.md": f"base {target[:9]}\n",
        "README.md": f"outside the root: {target[:8]}\n"})
    branch = read_text(repo, ["symbolic-ref", "--short", "HEAD"])
    return {"repo": repo, "base": base, "target": target, "head": head, "branch": branch}


def read_ref_state(repo: pathlib.Path) -> str:
    """Every ref, HEAD and every loose object: a refusal that wrote an object or moved a ref changes it."""
    objects = sorted(p.relative_to(repo / ".git" / "objects").as_posix()
                     for p in (repo / ".git" / "objects").glob("??/*"))
    return "\n".join([read_text(repo, ["for-each-ref"]), (repo / ".git" / "HEAD").read_text(encoding="utf-8"), *objects])


def run_fixture() -> int:
    failed = 0
    with build_scratch_dir(prefix="replay-") as scratch:
        fx = build_fixture_repo(pathlib.Path(scratch))
        repo, out_map = fx["repo"], pathlib.Path(scratch) / "map.json"
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}

        def run_verb(*extra, trailer=FX_TRAILER, commit=fx["target"]):
            argv = [sys.executable, os.path.abspath(__file__), "--base", fx["base"], "--commit", commit,
                    "--trailer-from", trailer, "--trailer-to", "Red-fix: fx leg", "--map", str(out_map), *extra]
            p = subprocess.run(argv, cwd=repo, env=env, capture_output=True)
            return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")

        def check_fixture_case(case, stage, undo, needle, **kw):
            nonlocal failed
            stage()
            before = read_ref_state(repo)
            rc, _out, err = run_verb(**kw)
            after = read_ref_state(repo)
            undo()
            why = ("" if rc == 2 else f"exit {rc}, not 2") or ("" if f"{SAY}: REFUSED — " in err and needle in err
                                                                 else f"stderr lacks '{needle}': {err.strip()}")
            why = why or ("" if before == after else "an object was written or a ref moved")
            failed += bool(why)
            print(f"{SAY}: fixture · {case} · " + (f"FAIL, {why}" if why else "ok"))

        note = repo / "records" / "note.md"
        check_fixture_case("the dirty tree", lambda: note.write_text("dirty\n", encoding="utf-8"),
                           lambda: run_git(repo, ["checkout", "-q", "--", "records/note.md"]), "records/note.md")
        check_fixture_case("a detached HEAD", lambda: run_git(repo, ["checkout", "-q", "--detach"]),
                           lambda: run_git(repo, ["checkout", "-q", fx["branch"]]), "HEAD is detached")
        check_fixture_case("a target outside the range", lambda: None, lambda: None, "is not in",
                           commit=fx["base"])
        check_fixture_case("a missing trailer line", lambda: None, lambda: None, "holds no line",
                           trailer="Red-fix: no such line")

        def write_signed_head():
            raw = run_git(repo, ["cat-file", "commit", fx["head"]]).decode("utf-8")
            hdr = [f"parent {fx['head']}" if ln.startswith("parent ") else ln
                   for ln in raw.partition("\n\n")[0].split("\n")]
            hdr.append("gpgsig -----BEGIN PGP SIGNATURE-----\n \n -----END PGP SIGNATURE-----")
            signed = run_git(repo, ["hash-object", "-t", "commit", "-w", "--stdin"],
                             stdin=("\n".join(hdr) + "\n\nsigned\n").encode("utf-8")).decode().strip()
            run_git(repo, ["update-ref", "refs/heads/signed", signed])
            run_git(repo, ["checkout", "-q", "signed"])

        def remove_signed_head():
            run_git(repo, ["checkout", "-q", fx["branch"]])
            run_git(repo, ["update-ref", "-d", "refs/heads/signed"])

        check_fixture_case("a signed commit", write_signed_head, remove_signed_head, "is signed")
        backup = f"refs/heads/backup/{fx['branch']}-pre-replay"
        check_fixture_case("an existing backup ref", lambda: run_git(repo, ["update-ref", backup, fx["base"]]),
                           lambda: run_git(repo, ["update-ref", "-d", backup]), "already exists")

        def check_rewrite_case() -> str:
            """The rewrite: the reason it failed, or "" where every check holds."""
            old_tree = read_text(repo, ["rev-parse", "HEAD^{tree}"])
            rc, out, err = run_verb("--body", "The leg read a detail.")
            new_head = read_text(repo, ["rev-parse", "HEAD"])
            mapping = json.loads(out_map.read_text(encoding="utf-8")) if out_map.is_file() else {}
            new_target = mapping.get(fx["target"], "")
            message = run_git(repo, ["log", "-1", "--format=%B", new_target or "HEAD"]).decode("utf-8")
            log = (repo / "records" / "log.md").read_text(encoding="utf-8")
            checks = (
                (rc == 0, f"exit {rc}: {err.strip()}"),
                (read_text(repo, ["rev-parse", "HEAD^{tree}"]) == old_tree, "the new head's tree is not the old"),
                (new_head == mapping.get(fx["head"]) and new_head != fx["head"], "the branch did not move to the new head"),
                (read_text(repo, ["rev-parse", backup]) == fx["head"], "the backup ref is not the old head"),
                (message == "fix: the target\n\nThe leg read a detail.\n\nPass: none\nRed-fix: fx leg\n\n",
                 f"the target's message is {message!r}"),
                (f"records: cite {new_target[:9]}" in run_git(repo, ["log", "-1", "--format=%s"]).decode(),
                 "the later message's citation was not remapped"),
                (log == f"fixed at {new_target[:7]}, in full {new_target}\n", f"records/log.md reads {log!r}"),
                ("remapped records/log.md" in out and "frozen spec records/builds/tFx/spec/one.md · 1 stale" in out,
                 "the remap did not print the record remapped and the spec frozen"),
                ((repo / "README.md").read_text(encoding="utf-8") == f"outside the root: {fx['target'][:8]}\n",
                 "a file outside the memory root was remapped"),
                (not run_git(repo, ["status", "--porcelain", "--untracked-files=no", "--", ".", ":!records"]).strip(),
                 "the work tree outside the remapped records is not clean"),
            )
            return next((w for ok, w in checks if not ok), "")

        try:
            why = check_rewrite_case()
        except OSError as exc:
            why = f"git refused a read: {exc}"
        failed += bool(why)
        print(f"{SAY}: fixture · one rewrite whose new head's tree equals the old · " + (f"FAIL, {why}" if why else "ok"))
    print(f"{SAY}: fixture · {failed} case(s) failed")
    return 1 if failed else 0


def parse_args(argv):
    p = argparse.ArgumentParser(prog="replay.py", description="replay one trailer edit over a branch, every tree kept")
    p.add_argument("--fixture", action="store_true", help="stage each refusal and one rewrite in a scratch repository")
    p.add_argument("--plan", action="store_true", help="refuse as the verb does, print what it would write, write nothing")
    p.add_argument("--base")
    p.add_argument("--commit")
    p.add_argument("--trailer-from")
    p.add_argument("--trailer-to")
    p.add_argument("--body")
    p.add_argument("--map")
    args = p.parse_args(argv)
    if not args.fixture and None in (args.base, args.commit, args.trailer_from, args.trailer_to):
        p.error("--base, --commit, --trailer-from and --trailer-to are required, or --fixture alone")
    return args


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.fixture:
        return run_fixture()
    try:
        return run_replay(args)
    except ReplayRefused as exc:
        print(f"{SAY}: REFUSED — {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"{SAY}: FAILED — {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
