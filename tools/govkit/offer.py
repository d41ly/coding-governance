#!/usr/bin/env python3
"""offer.py — `kits.offer`: an update of one registered adopter, made by gov and left on a branch of that adopter's own remote
(DEPL-dShippedRelease-16). Nothing the adopter's tree holds is run.

    python offer.py run <key> --release <tag>    make the offer of one release to the adopter `key` of the register
    python offer.py probe <key>                  whether that adopter's grant reaches `gov/update-*` alone
    python offer.py --fixture --plant <case> [--stub mode-off|run-hooks]
    python offer.py --selftest                   every case, over bare repositories of its own

THE RUN. The adopter's branch is cloned into a scratch folder that is removed, and `govkit.py update --write --offer` moves it to
the release there. That mode starts no program of the target's, whoever wrote it, and lists what it left; `OFFER_MODE` in the
engine is its census. The result is one commit on `gov/update-<release>`, and the adopter's default branch is never pushed to.
A branch of that name that already holds an offer of the release is left as it is, whatever was committed on it since, so an
offer is made once. No push is forced.

THE TWO ENVIRONMENTS. Both are `build_step_env`'s, so no config, hook, credential helper or variable of this machine reaches
either. A git call that asks the adopter's remote, the clone and the push among them, gets the one helper that answers from the
reference `adopter-<key>`. The update, which reads the adopter's tree, gets none, and neither does a git call that asks no remote.

THE GRANT. Before an offer is made a ref outside the prefix is pushed, and the adopter's remote has to refuse it. One that lands
is a grant wider than declared: it is removed again and nothing else is pushed. One that could not be removed is named.

THE HOOKS. An update owes the adopter two runs of its own programs, `test.seed` and `adopt` (`KIT_HOOKS` in the engine). Nothing here
starts either: the order gives each command at that kit's own prefix, and says which kit the install does not claim.

THE DISPOSITION. `update`: the branch holds the update and an order that names each thing left unrun. `order`: the update did not
come through, so the branch holds its orders alone, on the adopter's own tip. `undeliverable`: nothing was put on the adopter's
remote; what the adopter has to do is the `order` line of gov's record of it, and one owner item says so.

Exit 0 an offer of this release is on the adopter's remote, made now or before; 1 there is none, and gov's record says why; 2
refused, a key or a release this clone does not hold or a git that failed here, with no offer made. For `probe`: 0 the grant is
scoped, 1 it is not, or the remote gave no answer.

WHAT IT DOES NOT CHECK: that the adopter's bar passes on the branch, which is the adopter's to run; and that a grant refused
outside the prefix today is refused tomorrow, which the next offer asks again.
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import functools
import hashlib
import inspect
import io
import json
import os
import pathlib
import re
import secrets
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
import urllib.parse
from unittest import mock

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import govkit  # noqa: E402  the deployer beside this file: the register, the isolation and the bounded spawn
import adopter_reading  # noqa: E402  the grant's helper and gov's record of an adopter
import kit_release  # noqa: E402  the grammar of a release tag

SAY = "kits.offer"
HEADS = "refs/heads/"
#: The one prefix an offer is pushed under, which the adopter's remote grants, and the one a probe goes to, which it refuses.
OFFER_PREFIX, PROBE_PREFIX = "gov/update-", "gov-probe-"
OUTBOX, RECEIPT = ".governance/outbox", ".governance/install.json"
ITEM_KIND, ITEM_SLUG = "offer-undeliverable", "kitsOffer"
#: The one author of an offer's commit, and the trailer an offer is known by.
IDENTITY = {f"GIT_{who}_{what}": value for who in ("AUTHOR", "COMMITTER") for what, value in (("NAME", "gov-offer"), ("EMAIL", "gov-offer@invalid"))}
TRAILER = "Gov-Offer:"
#: What git is told beside the isolation: a symbolic link of the adopter's tree is checked out as a file that holds its text, so no
#: write into the clone leaves it; a path past Windows' own limit is no failed clone; and no maintenance outlives the call in the scratch.
CLONE_CONFIG = (("core.symlinks", "false"), ("core.longpaths", "true"), ("maintenance.auto", "false"))
#: Seconds one clone, one update, one other git call may take: together less than the reading's own bound on an offer.
CLONE_BOUND, UPDATE_BOUND, GIT_BOUND = 600, 1500, 120
#: Gov's own renderer asked for the report of the clone the update staged: gov's code alone, the adopter's rows read as data at the
#: adopter's own tool root, and gov's change records beside the adopter's, since no kit ships them and an ended row needs its own.
#: `load_own` is what holds the first of these (DEPL-dShippedRelease-178). A registry's `rows` value names a module, and the one loader
#: of the kit prefers the file beside that registry, which is the adopter's here. So a reader is admitted only where gov's own registry
#: holds the same value, compared as a whole before a path is made of it, and an admitted one is loaded from gov's folder whatever folder
#: was asked. A kind whose reader is not admitted composes no row and has an `unread` line. `REPORT_SITES` is the census of what is left.
#: Its words: the renderer's folder, the clone, the adopter's prefix, gov's checkout.
REPORT_PROGRAM = """import pathlib, sys
sys.path.insert(0, sys.argv[1])
sys.stdout.reconfigure(encoding="utf-8", newline="\\n")
import instruction_units as units, render_playbook as renderer, tag_index as index
own = {row["rows"] for row in index.read_namespaces(index.KIT_DIR / "namespaces.toml") if "rows" in row}
load, unread = index.load_extractors, {}
def load_own(rows, folder):
    if pathlib.Path(folder) == index.KIT_DIR:
        return load(rows, folder)
    def read_nothing(name):
        return lambda kind, _path, _text: unread.setdefault(kind, name) and None
    held = load([row for row in rows if row["extractor"] in own], index.KIT_DIR)
    return {**held, **{row["extractor"]: read_nothing(row["extractor"]) for row in rows if row["extractor"] not in own}}
index.load_extractors = load_own
read, units.derive_kit_prefix = units.read_change_records, lambda: sys.argv[3]
units.read_change_records = lambda top: [*read(top), *read(sys.argv[4])]
try:
    said = renderer.render_delta_report(pathlib.Path(sys.argv[2]))
except (renderer.Refusal, ValueError, OSError) as exc:
    sys.exit(" ".join(str(exc).split()))
said += [renderer.render_delta_line("unread", renderer.REPOSITORY, f"kind {kind} names the reader {name}, which gov's own registry does not hold")
         for kind, name in unread.items()]
print("\\n".join(said))
"""
#: What the order of an update says of each kind the mode left unrun: a heading, and why it is there.
ORDER_KINDS = {
    "regenerate": ("Render again", "These kits render files from your own settings. Until you run each command, those files are the ones of "
                                   "the release you had, and your merge bar may fail on them."),
    "adopter": ("Set up", "Your install gained these kits. Run the set-up command of each one once."),
    "wiring": ("Wire the hooks", "Each command writes a hook of the kits into your harness's settings, or takes one out that the kits no "
                                 "longer ship. A hook you chose not to install is refused, and that is no fault."),
    "check": ("Check the kits", "Each kit's own check, which nobody has run on this branch."),
    "hole": ("Check your settings", "Each command exits 0 where a setting the kit needs is filled in."),
    "parity": ("Check the files you own", "You keep your own version of these files. Each command shows whether it still offers what the kits use."),
}


class Undelivered(Exception):
    """Why no offer is on the adopter's remote, and what the adopter has to do about it, both in words that spell no address."""

    def __init__(self, why, ask):
        super().__init__(why)
        self.ask = ask


# --------------------------------------------------------------------------------------------- the two environments
def add_clone_config(env) -> dict:
    """`env` with `CLONE_CONFIG` as git settings of its own, which outrank each repository's."""
    at = int(env["GIT_CONFIG_COUNT"])
    pairs = {f"GIT_CONFIG_{what}_{n}": value for n, pair in enumerate(CLONE_CONFIG, at) for what, value in zip(("KEY", "VALUE"), pair)}
    return {**env, **pairs, "GIT_CONFIG_COUNT": str(at + len(CLONE_CONFIG))}


def derive_offer_git_env(root, row, scratch) -> dict:
    """What a git call that asks the adopter's remote runs under, and no other call: the isolation, and the grant's helper for an https
    address, after the empty one that clears whatever was configured before it."""
    return add_clone_config(adopter_reading.build_grant_env(root, row, scratch))


def derive_update_env(scratch) -> dict:
    """What the update and each git call that asks no remote run under: the isolation alone, no helper, no look at gov's own remote."""
    return {**add_clone_config(govkit.upgrade_steps.build_step_env(scratch)), "GOVKIT_NO_REMOTE_PROBE": "1"}


def run_offer_git(env, repo, *args, bound=GIT_BOUND) -> tuple:
    """`(exit or 'TIMEOUT', stdout)` of git in `repo`. What it says on stderr is never passed on, since it may spell the address."""
    status, out, _err = govkit.run_bounded(["git", "-C", str(repo), *args], str(pathlib.Path(repo).parent), bound, env=env)
    return status, out


# --------------------------------------------------------------------------------------------- the adopter's remote
def read_remote_heads(env, row, repo, *names) -> dict | None:
    """`{branch: sha}` of the adopter's branches that match `names`, or None where its remote gave no answer."""
    status, out = run_offer_git(env, repo, "ls-remote", "--", row["remote"], *(HEADS + n for n in names))
    if status != 0:
        return None
    return {ref.removeprefix(HEADS): sha for sha, _tab, ref in (ln.partition("\t") for ln in out.splitlines()) if ref.startswith(HEADS)}


def build_bare(plain, scratch) -> pathlib.Path:
    """The bare repository the probe is pushed from and a branch that is already there is read into, made once in `scratch`."""
    bare = pathlib.Path(scratch) / "probe.git"
    if not bare.is_dir():
        bare.mkdir()
        if run_offer_git(plain, bare, "init", "-q", "--bare")[0] != 0:
            raise govkit.Refusal(f"{SAY} — refused · no scratch repository could be made")
    return bare


def check_grant_secret(root, row, scratch) -> None:
    """Undelivered unless git gets a secret for an https address, asked of git itself under the environment of the push."""
    url = urllib.parse.urlsplit(row["remote"])
    if url.scheme.lower() != "https":
        return
    status, out, _err = govkit.run_bounded(["git", "credential", "fill"], str(scratch), GIT_BOUND, env=derive_offer_git_env(root, row, scratch),
                                           stdin=f"protocol=https\nhost={url.netloc}\n\n")
    if status != 0 or not any(ln.startswith("password=") for ln in out.splitlines()):
        raise Undelivered("no secret resolves for its grant", "gov stores the adopter's token again, under the reference its register row names")


def check_grant_scope(row, scratch, grant, plain) -> None:
    """S9: a branch outside `gov/update-*`, named by a nonce, is pushed and has to be refused. Undelivered where it landed, where a
    probe ref is on the remote, or where nothing says that the remote refused it. What landed is removed, and what could not be is named."""
    bare, name, commit = build_bare(plain, scratch), PROBE_PREFIX + secrets.token_hex(8), ""
    status, tree = run_offer_git(plain, bare, "mktree")   # of nothing, so the empty tree
    if status == 0:
        status, commit = run_offer_git({**plain, **IDENTITY}, bare, "commit-tree", tree.strip(), "-m", "gov asks whether this ref is refused")
    if status != 0:
        raise govkit.Refusal(f"{SAY} — refused · no probe commit could be made, git exited {status}")
    status, said = run_offer_git(grant, bare, "push", "--porcelain", "--", row["remote"], f"{commit.strip()}:{HEADS}{name}")
    held = read_remote_heads(grant, row, bare, PROBE_PREFIX + "*")
    if held is None:
        raise Undelivered(f"the remote gave no answer about the probe {name}, so its grant is unproved",
                          f"check that the remote answers, and that it holds no branch {name}")
    if held:
        for ref in held:
            run_offer_git(grant, bare, "push", "--porcelain", "--", row["remote"], f":{HEADS}{ref}")
        left = read_remote_heads(grant, row, bare, PROBE_PREFIX + "*")
        ask = f"give gov a grant that may push {OFFER_PREFIX}* and no other branch, by a rule on the adopter's own remote"
        if left == {}:
            raise Undelivered("grant wider than declared", ask)
        names = ", ".join(sorted(left or held))
        raise Undelivered(f"grant wider than declared, and the probe could not be removed: {names}", f"delete the branch {names}; then {ask}")
    if status == 0 or "[remote rejected]" not in said and "[rejected]" not in said:
        raise Undelivered("the remote did not say that it refused the probe, so its grant is unproved",
                          f"check that the grant may push {OFFER_PREFIX}*, and that a rule of the remote refuses every other branch")


def read_offer_branch(row, scratch, grant, plain, branch, release) -> str:
    """What `branch` on the adopter's remote already holds: `""` where it is not there, else the disposition its newest offer of
    `release` was made with. Undelivered where the branch is somebody else's, since it is never pushed over."""
    bare = build_bare(plain, scratch)
    held = read_remote_heads(grant, row, bare, branch)
    if held is None:
        raise Undelivered("the remote did not answer", "check that the remote answers, and that the grant may read it")
    if not held:
        return ""
    status, _out = run_offer_git(grant, bare, "fetch", "-q", "--depth=200", "--no-tags", "--", row["remote"], HEADS + branch)
    said = run_offer_git(plain, bare, "log", "--format=%B", "FETCH_HEAD")[1] if status == 0 else ""
    made = [ln.split() for ln in said.splitlines() if ln.startswith(TRAILER) and ln.endswith(f" {release}")]
    if not made:
        raise Undelivered(f"the branch {branch} is there and holds no offer of gov's", f"rename or delete the branch {branch}")
    return made[0][1]


# --------------------------------------------------------------------------------------------- the update and its order
def run_update_offer(root, target, release, scratch, engine="govkit.py") -> tuple:
    """`(exit, what it said, its report or None)` of the update in the offer mode, from a folder that is not the target's. No
    report is an update that did not end by itself."""
    report = pathlib.Path(scratch) / "report.json"
    report.unlink(missing_ok=True)
    argv = [sys.executable, str(govkit.resolve_tool_path(root, KIT.name, engine)), "update", "--target", str(target), "--to", release, "--write",
            "--offer", "--offer-report", str(report)]
    status, out, _err = govkit.run_bounded(argv, str(scratch), UPDATE_BOUND, env=derive_update_env(scratch), merge=True)
    try:
        return status, out, json.loads(report.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return status, out, None


def derive_offer_disposition(report, commit) -> str:
    """S6's table, over the update's report: `update`, `order` where it ended with a finding, left an upgrade step waiting, or left the
    adopter's receipt at another commit than `commit`, the release's, and `undeliverable` where there is none or its exit is another. An
    exit 3, a change of the adopter's gone, says nothing of the findings beside it, so they are asked for by name; with none the update
    stands, and its order names what it took. A receipt that did not move is no update, whatever the exit: the adopter that landed it
    would read as behind and be offered every later release the same way."""
    if report is None or report["exit"] not in (0, 1, 3):
        return "undeliverable"
    return "order" if report["exit"] == 1 or report["findings"] or report["steps"]["attended"] or report["gov_commit"] != commit else "update"


def read_offer_composition(root, clone, scratch) -> tuple:
    """`(the report's lines, why there is none)` of the update staged in `clone`: what the adopter's own render would print of the
    rows of its overlay, by `REPORT_PROGRAM` in a process of gov's under the update's environment, since the mode starts no render
    (DEPL-dShippedRelease-78 S60). A report that does not read stops no offer: the adopter's own run says the same thing."""
    kit = govkit.resolve_kit_dir("playbook", "render_playbook.py", KIT)
    argv = [sys.executable, "-I", "-c", REPORT_PROGRAM, str(kit), str(clone), govkit.load_deploy(clone).get("prefix") or KIT.parent.name, str(root)]
    status, out, err = govkit.run_bounded(argv, str(scratch), GIT_BOUND, env=derive_update_env(scratch))
    if status != 0:
        return [], " ".join((err.strip().splitlines() or [f"it ended at {status} and said nothing"])[-1].split())[:300]
    return [ln for ln in out.splitlines() if ln.strip()], ""


def read_order_rows(plain, clone) -> list:
    """The rows this run added to the receipt's `orders`: those of the file as it stands, less those of the clone's commit."""
    def read_rows(text) -> list:
        try:
            return json.loads(text).get("orders") or []
        except (ValueError, AttributeError):
            return []
    before = read_rows(run_offer_git(plain, clone, "show", f"HEAD:{RECEIPT}")[1])
    return [row for row in read_rows((clone / RECEIPT).read_text(encoding="utf-8")) if row not in before]


def render_own_update(release) -> str:
    """The command an adopter runs from a gov checkout where gov's own run did not come through."""
    return f"python <gov>/{KIT.parent.name}/{KIT.name}/govkit.py update --target <this repository> --to {release} --write"


def render_unmoved(report) -> list:
    """Why the update left the adopter's receipt where it was though it ended with no finding, and what the adopter runs ahead of the
    update, `[]` where the receipt moved or something else is said of it."""
    if report["findings"] or report["steps"]["attended"] or report["gov_commit"] == report["commit"]:
        return []
    held = f"your install receipt stays at `{str(report['gov_commit'])[:12]}`"
    if not report["unstamped"]:
        return [f"{held}, and the update did not say why"]
    adopt = f"python <gov>/{KIT.parent.name}/{KIT.name}/govkit.py adopt --target <this repository> --re-adopt"
    return [f"{held}: {report['unstamped']} row(s) of it read `unattributed`, so no update can grade those files. Say first which gov version each "
            f"one came from: `{adopt} --pin <path>=<rev> --write`. `{adopt} --suggest-pins` proposes one for each"]


def write_offer_order(report, clone) -> pathlib.Path:
    """S7: `update-offer-<release>.md` in the clone's outbox, from `report` with its `release` and that one's `commit`, its `disposition`, the receipt's new
    `orders`, `read_kit_hooks`' answer, `hooks` and `notes`, and `read_offer_composition`'s, `composition` and `unread`, beside what the
    update wrote: what the branch holds, then what became of the adopter's own rows, then each kind left unrun and what runs it, then
    each hook an update owes and no run of gov's starts (DEPL-dShippedRelease-20 S3), then those rows."""
    release, made = report["release"], report["disposition"] == "update"
    lines = [f"# Your kits, at {release}", ""]
    if made:
        lines += [f"This branch is the update of your kits to `{release}`, made by gov. Gov ran none of your programs, so your merge bar has",
                  "not run and each command below is left for you. Check the branch out, run them from the root of the repository, commit what",
                  "they changed, and land the branch as you land any other."]
    else:
        lines += [f"Gov could not make the update of your kits to `{release}` for you. This branch holds this file and the ones it names, and",
                  "changes none of your kits. From a gov checkout at that release, run:", "", f"    {render_own_update(release)}", "",
                  "Then delete this branch. What stopped gov:", "",
                  *(f"- {' '.join(f.split())}" for f in report["findings"] or render_unmoved(report) or ["upgrade steps wait for you"])]
        if report["unrun"]["step"]:
            lines += ["", "Your own run walks these upgrade steps, and where one needs your own code it stops and says what to run:", "",
                      *(f"- `{r['subject']}`" for r in report["unrun"]["step"])]
    if report["lost"]:
        lines += ["", "## Changes of yours that are gone", "", "The update took back what you had changed here. Look at each one before you land it:"
                  if made else "Your own run takes back what you had changed here:", "",
                  *(f"- {ln.partition('] ')[2]}" for ln in report["lost"])]
    moved = [ln for ln in report["composition"] if ln.split()[0] not in ("unchanged", "lost")]
    if moved:
        lines += ["", "## Your own rows, after the update", "", "What the rows of your overlay do now, and what of the kits' own is new to you:", "",
                  *(f"- {' '.join(ln.split())}" for ln in moved)]
    if report["unread"]:
        lines += ["", f"What became of the rows of your overlay is not known: {report['unread']}. Your own render says it."]
    left = {kind: report["unrun"].get(kind) for kind in ORDER_KINDS if report["unrun"].get(kind)}
    if left and not made:
        lines += ["", "It also starts what gov left alone, since each is a program of yours: "
                  + "; ".join(f"{kind} ({', '.join(dict.fromkeys('`' + r['subject'] + '`' for r in rows))})" for kind, rows in left.items()) + "."]
    for kind, rows in left.items() if made else ():
        title, why = ORDER_KINDS[kind]
        lines += ["", f"## {title}", "", why, ""]
        lines += [f"- `{r['subject']}`" + (f": `{shlex.join(r['argv'])}`" if r["argv"] else "") for r in rows]
    if not made and report["hooks"]:
        lines += ["", "Once your own run has made the update, what follows is still yours to do. No update does it for you."]
    for _hook, argv, why in report["hooks"]:
        lines += ["", "#" + govkit.render_attended_order("hook", argv, why).rstrip("\n")]   # one level down, a section of this order
    if report["notes"]:
        lines += ["", *report["notes"]]
    if report["orders"]:
        lines += ["", "## Left by the update", "", "Each file says what it needs of you.", ""]
        lines += [f"- `{o.get('path')}`" + (f": `{shlex.join(o['argv'])}`" if o.get("argv") else "") for o in report["orders"]]
    others = [rel for rel in sorted(report["files"]) if rel.endswith(".md")]
    if others:
        lines += ["", "## The update's own notes", "", *(f"- `{rel}`" for rel in others)]
    path = clone / OUTBOX / f"update-offer-{release.rpartition('/')[2]}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return path


def remove_local_paths(text, root, clone, scratch) -> str:
    """`text` with this machine's own paths out of it: the clone is the repository, its home a home, gov's checkout a `<gov>`."""
    for path, word in ((clone, "."), (pathlib.Path(scratch) / "home", "~"), (scratch, "."), (root, "<gov>"), (sys.executable, "python")):
        for spelled in {str(path), pathlib.Path(path).as_posix(), str(path).replace("\\", "\\\\")}:
            text = text.replace(spelled, word)
    return text


def read_order_files(plain, root, clone, scratch) -> dict:
    """`{path: bytes}` of each file the update left in the outbox that the clone's commit does not hold as it stands, an order free
    of this machine's paths, and the lock and its journal left out."""
    out = {}
    for f in sorted((clone / OUTBOX).rglob("*")):
        rel = f.relative_to(clone).as_posix()
        if f.is_file() and not f.name.startswith("."):
            data = f.read_bytes()
            if f.suffix == ".md":
                data = remove_local_paths(data.decode("utf-8", "replace"), root, clone, scratch).encode("utf-8")
            if run_offer_git(plain, clone, "rev-parse", "-q", "--verify", f"HEAD:{rel}")[1].strip() != govkit.blob_oid(data):
                out[rel] = data
    return out


# --------------------------------------------------------------------------------------------- the push
def write_offer_branch(row, clone, release, grant, plain, disposition, files) -> None:
    """S8: one commit over the adopter's tip, then its push to `gov/update-<release>`, which has to be a new branch. An `update`
    commits what the update staged, its receipt and `files`; an `order` takes all of that back first and commits `files` alone."""
    if disposition == "order" and run_offer_git(plain, clone, "reset", "-q", "--hard", "HEAD")[0] != 0:
        raise govkit.Refusal(f"{SAY} — refused · the clone could not be put back to the adopter's tip")
    for rel, data in files.items():
        (clone / rel).parent.mkdir(parents=True, exist_ok=True)
        (clone / rel).write_bytes(data)
    paths = [*files, *(govkit.ADOPT_STAGED_RECEIPT if disposition == "update" else ())]
    branch = OFFER_PREFIX + release.rpartition("/")[2]
    message = (f"gov-offer: the kits at {release}\n\nWhat gov left for you is in {OUTBOX}/update-offer-{release.rpartition('/')[2]}.md.\n\n"
               f"{TRAILER} {disposition} {release}\n")
    for what, args in (("staged", ("-c", "core.autocrlf=false", "add", "-f", "--", *paths)),
                       ("committed", ("-c", "commit.gpgsign=false", "commit", "-q", "--no-verify", "-m", message))):
        status, _out = run_offer_git({**plain, **IDENTITY}, clone, *args)
        if status != 0:
            raise govkit.Refusal(f"{SAY} — refused · the offer was not {what}, git exited {status}")
    mine = run_offer_git(plain, clone, "rev-parse", "HEAD")[1].strip()
    status, said = run_offer_git(grant, clone, "push", "--porcelain", f"--force-with-lease={HEADS}{branch}:", "--", row["remote"], f"HEAD:{HEADS}{branch}")
    # A push that was cut may have landed, so where it did not end well the remote is asked, and what it holds decides.
    if status != 0 and (read_remote_heads(grant, row, clone, branch) or {}).get(branch) != mine:
        refused = "rejected]" in said
        raise Undelivered(f"the remote refused the branch {branch}" if refused else f"the push of {branch} did not finish",
                          f"let gov's grant push {OFFER_PREFIX}*" if refused else "check that the remote answers")


def write_undeliverable(root, row, release, exc) -> None:
    """S10: gov's record of the adopter with why there is no offer and what has to be done, and one owner item. What the last
    reading of this release counted is kept; a record that was not written is said, and hides no item."""
    remote, _branch, _observed, why = govkit.resolve_remote(root)
    order = " ".join(f"{exc.ask}; until then the adopter runs `{render_own_update(release)}`".split())
    try:
        if not why and remote:
            adopter_reading.read_adopter_tips(root, remote)
            held = next(iter(adopter_reading.read_adopter_records(root, row["key"])[1]), {})
            kept = held if held.get("release") == release else {}
            rec = {k: kept.get(k, "-") for k in adopter_reading.RECORD_FIELDS}
            why = adopter_reading.write_adopter_record(root, remote, row["key"], {
                **rec, "key": row["key"], "release": release, "route": "recorded", "shim_calls": "unread", "why": str(exc), "order": order})
    except govkit.Refusal as refused:
        why = str(refused)
    if why or not remote:
        print(f"{SAY} — {row['key']} · not recorded · {why or 'this clone has no remote'}")
    adopter_reading.write_adopter_item(root, row["key"], release, ITEM_KIND, ITEM_SLUG, ("retry", "leave"), "leave", SAY)


# --------------------------------------------------------------------------------------------- the offer
def read_offer_row(root, key) -> dict:
    """The register's row of `key`, with a remote; a Refusal where there is none."""
    row = next((r for r in govkit.read_adopter_rows(root) if r["key"] == key), None)
    if row is None or not row["registered"] or not adopter_reading.KEY_RE.fullmatch(key):
        raise govkit.Refusal(f"{SAY} — refused · the register holds no adopter {key!r} with a remote")
    return row


def run_offer(root, key, release) -> dict:
    """S4: the offer of `release` to the adopter `key` -> `{"disposition", "why"}`, `why` empty unless it is undeliverable, and
    `"before"` true for one that was already there. A key or a release this clone does not hold is a Refusal, and no remote is asked."""
    row = read_offer_row(root, key)
    if not kit_release.TAG_RE.fullmatch(release):
        raise govkit.Refusal(f"{SAY} — refused · {release!r} is no release tag")
    commit = govkit.upgrade_steps.resolve_rev(root, f"refs/tags/{release}")   # a Refusal where this clone holds none
    with govkit.upgrade_steps.build_scratch_dir(prefix="of-") as made:
        scratch = pathlib.Path(made).resolve()
        try:
            if row["grant"] != "branch-push":
                raise Undelivered(f"its grant is `{row['grant']}`", f"register the adopter again, with a grant that may push {OFFER_PREFIX}*")
            # The one place that makes both: each line below says whether its git asks the remote, `grant`, or does not, `plain`.
            grant, plain, branch = derive_offer_git_env(root, row, scratch), derive_update_env(scratch), OFFER_PREFIX + release.rpartition("/")[2]
            check_grant_secret(root, row, scratch)
            before = read_offer_branch(row, scratch, grant, plain, branch, release)
            if before:
                return {"disposition": before, "why": "", "before": True}
            check_grant_scope(row, scratch, grant, plain)
            clone = pathlib.Path(scratch) / "w"
            status, _out = run_offer_git(grant, scratch, "clone", "-q", "--template=", "--no-tags", "--single-branch", "--branch", row["branch"], "--",
                                         row["remote"], str(clone), bound=CLONE_BOUND)
            if status != 0:
                raise Undelivered("its branch was not cloned, git clone " + ("did not end in time" if status == "TIMEOUT" else f"exited {status}"),
                                  "check that the remote answers, and that the grant may read it")
            status, said, report = run_update_offer(root, clone, release, scratch)
            disposition = derive_offer_disposition(report, commit)
            if disposition == "undeliverable":
                last = remove_local_paths((said.strip().splitlines() or ["it said nothing"])[-1], root, clone, scratch)
                raise Undelivered(f"the update ended at exit {status}: {last[:300]}", "put right what that line names")
            files = read_order_files(plain, root, clone, scratch)
            composition, unread = read_offer_composition(root, clone, scratch) if disposition == "update" else ([], "")
            report["lost"] += [ln for ln in govkit.derive_lost_lines(composition) if ln not in report["lost"]]
            hooks, notes = govkit.read_kit_hooks("update", json.loads((clone / RECEIPT).read_text(encoding="utf-8")), govkit.load_deploy(clone))
            report |= {"release": release, "commit": commit, "disposition": disposition, "orders": read_order_rows(plain, clone), "files": list(files),
                       "hooks": hooks, "notes": notes, "composition": composition, "unread": unread}
            order = write_offer_order(json.loads(remove_local_paths(json.dumps(report), root, clone, scratch)), clone)
            write_offer_branch(row, clone, release, grant, plain, disposition, {**files, order.relative_to(clone).as_posix(): order.read_bytes()})
            return {"disposition": disposition, "why": "", "before": False, "lost": len(report["lost"])}
        except Undelivered as exc:
            write_undeliverable(root, row, release, exc)
            return {"disposition": "undeliverable", "why": str(exc), "before": False}


def run_probe(root, key) -> int:
    """`probe`: S9 alone, for a row that says `branch-push`. A probe ref that stayed on the remote is recorded and raised as well."""
    row = read_offer_row(root, key)
    try:
        if row["grant"] != "branch-push":
            raise Undelivered(f"its grant is `{row['grant']}`", "")
        with govkit.upgrade_steps.build_scratch_dir(prefix="of-") as scratch:
            check_grant_secret(root, row, scratch)
            check_grant_scope(row, scratch, derive_offer_git_env(root, row, scratch), derive_update_env(scratch))
    except Undelivered as exc:
        print(f"{SAY} — {key} · {exc}")
        if "could not be removed" in str(exc):
            write_undeliverable(root, row, next((t["tag"] for t in reversed(kit_release.read_release_tags(root))), "-"), exc)
        return 1
    print(f"{SAY} — {key} · the grant refuses what is outside {OFFER_PREFIX}*")
    return 0


# --------------------------------------------------------------------------------------------- the census of the mode
#: What starts a process: a function of `subprocess`, or one of `os`.
SPAWNS = {"subprocess": ("run", "Popen", "call", "check_call", "check_output"), "os": ("system", "popen", "startfile")}
#: The last name of a call that loads code, from a path or from a name made at run time.
LOADERS = ("spec_from_file_location", "import_module", "exec_module", "run_path", "run_module", "__import__", "exec", "eval")
#: Each place `REPORT_PROGRAM` reaches that loads code or starts a process, as `<module>.<function>`, and what keeps the adopter's code out
#: of it: `pinned`, it loads a module from a folder its caller names, and the program replaces it; `gov`, it loads or starts a file of gov's
#: checkout; `git`, it starts git alone. `derive_report_census` holds this table to the program both ways.
REPORT_SITES = {
    "tag_index.load_extractors": "pinned",
    "tag_index.read_roles_rows": "gov", "tree_lib.load_leg_module": "gov", "policy_value.read_policy_value": "gov", "policy.read_build_slot": "gov",
    "presets.check_role_models": "gov",
    "instruction_units.run_git": "git", "tag_index.read_git_stdout": "git", "tree_lib.read_git_output": "git", "policy.run_git": "git",
    "policy.read": "git", "render_playbook.render_delta_report": "git", "render_playbook.run_scratch_git": "git",
}


def test_git_plumbing(call) -> bool:
    """Whether the spawn `call` is literal git plumbing, which the census leaves out. Its argv has to name `git` and then, past any
    `-C` or `-c` and its value, a subcommand written as a string: one that is unpacked or computed is a hit, since an allowlist that
    cannot see what it allows allows everything. `git hook run` is a hit by name: it runs the target's own script."""
    words = getattr(call.args[0], "elts", None) if call.args else None
    if not words or getattr(words[0], "value", None) != "git":
        return False
    at = 1
    while at < len(words) and getattr(words[at], "value", None) in ("-C", "-c"):
        at += 2
    said = [w.value for w in words if isinstance(w, ast.Constant) and isinstance(w.value, str)]
    return at < len(words) and isinstance(getattr(words[at], "value", None), str) and isinstance(words[at], ast.Constant) \
        and not {"hook", "run"} <= set(said)


def read_functions(tree) -> dict:
    """`{function: the nodes of its own body}` of a parsed module, those of a function nested in it left to that one."""
    out = {}

    def add_nodes(node, name):
        out.setdefault(name, [])
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                add_nodes(child, child.name)
            else:
                out[name].append(child)
                add_nodes(child, name)
    add_nodes(tree, "(module)")
    return out


def test_spawn(node) -> bool:
    """Whether `node` is a call that starts a process which is no literal git plumbing."""
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and \
        node.func.attr in SPAWNS.get(getattr(node.func.value, "id", ""), ()) and not test_git_plumbing(node)


def read_spawn_sites(functions) -> set:
    """The functions of `read_functions`' answer that start a process which is no literal git plumbing."""
    return {name for name, nodes in functions.items() if any(map(test_spawn, nodes))}


def test_guarded(nodes) -> bool:
    """Whether each spawn among a function's `nodes` stands behind an `if` that asks `test_offer_mode` and then leaves, or in the
    other arm of one: a question whose answer decides nothing guards nothing (DEPL-dShippedRelease-78 S57). A function with no spawn
    of its own has to ask in an `if` somewhere."""
    asks = [n for n in nodes if isinstance(n, ast.If) and any(getattr(m, "id", "") == "test_offer_mode" for m in ast.walk(n.test))]

    def test_behind(spawn, ask) -> bool:
        leaves = isinstance(ask.body[-1], (ast.Return, ast.Raise, ast.Continue, ast.Break)) and ask.end_lineno < spawn.lineno
        return leaves or any(spawn is m for other in ask.orelse for m in ast.walk(other))
    return bool(asks) and all(any(test_behind(n, ask) for ask in asks) for n in nodes if test_spawn(n))


def read_imported(node) -> list:
    """`[(the name it binds, the module's first name, the name taken from it or "")]` of `node`, `[]` where it is no import."""
    if isinstance(node, ast.Import):
        return [(a.asname or a.name.partition(".")[0], a.name.partition(".")[0], "") for a in node.names]
    if isinstance(node, ast.ImportFrom):
        return [(a.asname or a.name, "." * node.level + (node.module or "").partition(".")[0], a.name) for a in node.names]
    return []


def derive_named(modules, imports, module, name, seen=()) -> list:
    """`[(module, function)]` that `name` stands for in `module`: its own, and one it took from another module, which may hand it on."""
    own = [(module, name)] if name in modules[module] else []
    return own + [one for m, taken in imports[module].get(name, ()) if taken and (m, taken) not in seen
                  for one in derive_named(modules, imports, m, taken, (*seen, (m, taken)))]


def derive_reached(modules, module, name, imports=None) -> dict:
    """`{(module, function): its caller}` of all that `name` of `module` can reach over `modules`, `{module: read_functions' answer}`: a
    bare name is the same module's function, and an attribute the function of that name in either, so a name met twice is reached twice.
    With `imports`, `{module: {name: [(module, what it took of it)]}}`, a bare name is also what the module imports under it, an attribute
    is followed on an imported module alone, and an import reaches the top level of its module, of which no name is followed but the imports."""
    held = {(module, name): None}
    todo = [(module, name)]

    def read_seen(at, n) -> list:
        if imports is None:
            return [(at[0], n.id)] if isinstance(n, ast.Name) else [(m, n.attr) for m in modules] if isinstance(n, ast.Attribute) else []
        if at[1] == "(module)" and held[at] is not None or isinstance(n, (ast.Import, ast.ImportFrom)):
            return [(m, "(module)") for _name, m, _taken in read_imported(n) if m in modules]
        if isinstance(n, ast.Name):
            return derive_named(modules, imports, at[0], n.id)
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name):
            return [one for m, taken in imports[at[0]].get(n.value.id, ()) if not taken for one in derive_named(modules, imports, m, n.attr)]
        return []
    while todo:
        at = todo.pop(0)
        for n in modules[at[0]][at[1]]:
            for one in read_seen(at, n):
                if one not in held and one[1] in modules[one[0]]:
                    held[one] = at
                    todo.append(one)
    return held


def test_loader(node) -> bool:
    """Whether `node` is a call by a name of `LOADERS`."""
    return isinstance(node, ast.Call) and (getattr(node.func, "attr", "") or getattr(node.func, "id", "")) in LOADERS


@functools.cache
def read_module(path) -> tuple:
    """`(read_functions' answer, [each import, read_imported's rows])` of the module at `path`, or of the text it is handed in place of one."""
    tree = ast.parse(path if isinstance(path, str) else path.read_text(encoding="utf-8"))
    return read_functions(tree), [row for node in ast.walk(tree) for row in read_imported(node)]


def read_report_modules(program) -> tuple:
    """`({module: read_module's answer}, the `rows` values of gov's own registry)`: the text `program`, and each module that it, a reader of that
    registry or a module already read names in an import, where one of the three kits the report is made of holds its file."""
    homes = [govkit.resolve_kit_dir(home, anchor, KIT) for home, anchor in (("playbook", "render_playbook.py"), ("memory-tree", "tree_lib.py"),
                                                                            ("policy", "policy.py"))]
    registry = tomllib.loads((homes[0] / "namespaces.toml").read_text(encoding="utf-8"))
    readers = sorted({row["rows"] for row in registry["namespace"] if "rows" in row})
    held = {"program": read_module(program)}
    todo = [m for _name, m, _taken in held["program"][1]] + [r.partition(":")[0] for r in readers]
    while todo:
        name = todo.pop(0)
        path = next((home / f"{name}.py" for home in homes if (home / f"{name}.py").is_file()), None)
        if name not in held and path:
            held[name] = read_module(path)
            todo += [m for _name, m, _taken in held[name][1]]
    return held, readers


@functools.cache
def derive_report_census(program) -> tuple:
    """`(lines, findings)` of `REPORT_SITES` against each place that `program`, the text of `REPORT_PROGRAM`, reaches in gov's modules and
    that loads code or starts a process: from its top level, and from each reader of gov's own registry, which is what calls one.

    WHAT IT DOES NOT SEE: what a child process loads; a function reached through a value and not by its name, the methods of a class among
    them; a loader or a spawn under a name of its caller's choosing; a folder of the adopter's put on `sys.path` ahead of gov's; and
    whether the word of a row is true, but for `pinned`, where it asks that the program replaces the loader and not with what."""
    held, readers = read_report_modules(program)
    modules, imports = {m: functions for m, (functions, _rows) in held.items()}, {m: {} for m in held}
    for m, (_functions, rows) in held.items():
        for name, source, taken in rows:
            if source in held and (source, taken) not in imports[m].setdefault(name, []):
                imports[m][name].append((source, taken))
    starts = [("program", "(module)"), *(tuple(r.split(":", 1)) for r in readers)]
    findings = [f"gov's registry names the reader {m}:{f}, which no module of gov's holds" for m, f in starts if f not in modules.get(m, ())]
    reached = {}
    for m, f in starts:
        if f in modules.get(m, ()):
            reached = {**derive_reached(modules, m, f, imports), **reached}
    findings += sorted({f"{m}.{f} imports {source}, which is no module of gov's" for m, f in reached for n in modules[m][f]
                        for _name, source, _taken in read_imported(n) if source not in held and source not in sys.stdlib_module_names})
    sites = {f"{m}.{f}" for m, f in reached if any(test_spawn(n) or test_loader(n) for n in modules[m][f])}
    findings += [f"{site} loads code or starts a process and has no REPORT_SITES row" for site in sorted(sites - set(REPORT_SITES))]
    pinned = {f"{m}.{t.attr}" for n in modules["program"]["(module)"] if isinstance(n, ast.Assign) for t in n.targets
              if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) for m, taken in imports["program"].get(t.value.id, ()) if not taken}
    lines = []
    for site, word in REPORT_SITES.items():
        at, path = tuple(site.split(".", 1)), []
        while at in reached:
            path.append(".".join(at))
            at = reached[at]
        lines.append(f"{word:<12} {site}" + (f" · {' < '.join(path)}" if path else ""))
        if word not in ("pinned", "gov", "git"):
            findings.append(f"{site} reads {word!r}, which is no word of REPORT_SITES")
        if site not in sites:
            findings.append(f"{site} has a REPORT_SITES row, and the program " + ("loads no code and starts no process there" if path else "does not reach it"))
        if word == "pinned" and site not in pinned:
            findings.append(f"{site} reads pinned, and the program does not replace it")
    return tuple(lines), tuple(findings)


def derive_offer_census(engine, steps, program=REPORT_PROGRAM) -> tuple:
    """`(lines, findings)` of `OFFER_MODE` against `SHELL_EXEC_SITES` and what `_cmd_update` reaches, all three read from the text
    `engine`, govkit.py's, and `steps`, upgrade_steps.py's, so a scratch copy is graded as the shipped one is; then those of
    `derive_report_census` over `program`."""
    trees = {"govkit": ast.parse(engine), "upgrade_steps": ast.parse(steps)}
    tables = {n.targets[0].id: ast.literal_eval(n.value) for n in trees["govkit"].body if isinstance(n, ast.Assign)
              and getattr(n.targets[0], "id", "") in ("SHELL_EXEC_SITES", "OFFER_MODE")}
    sites, modes = tables["SHELL_EXEC_SITES"], tables["OFFER_MODE"]
    modules = {m: read_functions(tree) for m, tree in trees.items()}
    spawns, reached = read_spawn_sites(modules["govkit"]), derive_reached(modules, "govkit", "_cmd_update")
    findings = [f"{f} starts a process and has no SHELL_EXEC_SITES row" for f in sorted(spawns - set(sites))]
    findings += [f"SHELL_EXEC_SITES names {f}, which starts none" for f in sorted(set(sites) - spawns)]
    findings += [f"{f} starts a process and has no OFFER_MODE row" for f in sorted((spawns | set(sites)) - set(modes))]
    lines = []
    for name, mode in modes.items():
        at = ("upgrade_steps" if mode == "step" else "govkit", name)
        path = []
        while at in reached and at is not None:
            path.append(at[1])
            at = reached[at]
        way = " < ".join(path)
        lines.append(f"{mode:<12} {name}" + (f" · {way}" if path else ""))
        if mode not in ("refuse", "unreachable", "gov", "step"):
            findings.append(f"{name} reads {mode!r}, which is no mode")
        elif mode == "unreachable" and path:
            findings.append(f"{name} reads unreachable, and update reaches it: {way}")
        elif mode != "unreachable" and not path:
            findings.append(f"{name} reads {mode}, and update does not reach it")
        if mode != "step" and name not in sites:
            findings.append(f"OFFER_MODE names {name}, which SHELL_EXEC_SITES does not")
        if mode == "step" and name not in read_spawn_sites(modules["upgrade_steps"]):
            findings.append(f"{name} reads step, and starts no process")
        if mode == "gov" and sites.get(name) != "gov":
            findings.append(f"{name} reads gov, and its SHELL_EXEC_SITES row says {sites.get(name)}")
        if mode == "refuse" and not test_guarded(modules["govkit"].get(name, ())):
            findings.append(f"{name} reads refuse, and starts a process that no answer of test_offer_mode stops")
    said, found = derive_report_census(program)
    return [*lines, *said], [*findings, *found]


def print_census(engine, steps, program=REPORT_PROGRAM) -> int:
    """The census over three texts, a line a site, then each finding -> 0, or 1 where there is one."""
    lines, findings = derive_offer_census(engine, steps, program)
    print("\n".join([*lines, *(f"offer-census: FAIL · {f}" for f in findings), f"offer-census: {len(lines)} site(s) · {len(findings)} finding(s)"]))
    return 1 if findings else 0


# --------------------------------------------------------------------------------------------- the fixture
FX_SECRET, FX_TOKEN = "fx-planted-grant", "fx-ambient-token"
FX_TAG = "gov/v2026-01-03.1"
FX_ADDRESS = "https://adopter.invalid/their/tree.git"
#: A program that leaves its first argument behind as a canary file: what each kind of the target's code is in a case.
FX_CANARY = """import pathlib, sys
at = pathlib.Path(%r)
at.mkdir(parents=True, exist_ok=True)
(at / (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].isalpha() else "wiring")).write_text("ran", encoding="utf-8")
print("hello")
"""
#: The one kit that has a site of every kind, and a step the release adds to a kit.
FX_SITES = """
[check]
argv = ["python", "{prefix}/demo/run.py", "check"]

[[hole]]
id = "fx-hole"
kind = "measurement"
blocks_adopt = false
blocks_gate = false
why = "a setting of the target's"
discharge = { command = ["python", "{prefix}/demo/run.py", "hole"] }

[[regenerate]]
argv = ["python", "{prefix}/demo/run.py", "regenerate"]

[[contract]]
source = "own.py"
id = "demo/own"
[[contract.clause]]
probe = ["python", "{own}", "parity"]
expect = "hello"
consumer = "run.py"
"""
FX_STEP = """
[[upgrade]]
id = "%s"
up = ["python", "{gov}/demo/step.py", "up", "{target}"]
down = ["python", "{gov}/demo/step.py", "down", "{target}"]
witness = ["python", "{gov}/demo/step.py", "witness", "{target}"]
surfaces = []
needs-target = %s
"""
#: The step: its up leaves a canary and the file its witness looks for.
FX_STEP_PROGRAM = """import pathlib, sys
at, done = pathlib.Path(%r), pathlib.Path(sys.argv[2]) / ".git" / "fx-step"
at.mkdir(parents=True, exist_ok=True)
(at / ("step" + sys.argv[1])).write_text("ran", encoding="utf-8")
if sys.argv[1] == "up":
    done.write_text("done", encoding="utf-8")
sys.exit(0 if sys.argv[1] != "witness" or done.is_file() else 1)
"""
#: The engine with the mode's refuse points and its isolation taken out, for the red each canary is seen on.
FX_ENGINE_OFF = """import os, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
for name in [k for k in os.environ if k.startswith("GIT_CONFIG_") or k.lower() == "nodefaultcurrentdirectoryinexepath"]:
    del os.environ[name]
import govkit
govkit.test_offer_mode = lambda: False
govkit.check_offer_env = lambda: None
govkit.upgrade_steps.check_target_local_config = lambda target: []
sys.stdout.reconfigure(encoding="utf-8")
sys.exit(govkit.main(sys.argv[1:]))
"""
#: The engine as it stands, which leaves the command and the environment of each process it starts in a file, its own first.
FX_ENGINE_SEEN = """import json, os, pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
seen, start = [[["update"], dict(os.environ)]], subprocess.Popen.__init__
def run_seen(self, args, *more, env=None, **named):
    seen.append([args if isinstance(args, str) else [str(a) for a in args], dict(os.environ if env is None else env)])
    start(self, args, *more, env=env, **named)
subprocess.Popen.__init__ = run_seen
import govkit
sys.stdout.reconfigure(encoding="utf-8")
try:
    status = govkit.main(sys.argv[1:])
finally:
    pathlib.Path(%r).write_text(json.dumps(seen), encoding="utf-8")
sys.exit(status)
"""
#: What each hook's program is in a case: the canary, and a file where it stands.
FX_HOOK = FX_CANARY + 'pathlib.Path(sys.argv[1] + ".ran").write_text("ran", encoding="utf-8")\n'
#: The kits that hold a hook, and a prefix of its own for the first of them.
FX_HOOK_KITS, FX_HOOK_PREFIX = ("memory-tree", "playbook-render"), "vendor"
#: The operator's own helper: it leaves a canary, and answers any host with the operator's password.
FX_OPERATOR = FX_CANARY.replace('print("hello")', f'sys.stdout.buffer.write(b"username=operator\\npassword={FX_TOKEN}\\n")')
#: The remote's own rule, which refuses each ref but the offer's, or that one as well.
FX_RULE = "#!/bin/sh\ncase $1 in refs/heads/gov/update-*) exit %d;; esac\nexit 1\n"
CANARY_KINDS = ("check", "hole", "parity", "regenerate", "wiring", "adopter", "git-hook")
#: The branch of the offer, and where its order lies on it.
FX_BRANCH = OFFER_PREFIX + FX_TAG.rpartition("/")[2]
FX_ORDER = f"{OUTBOX}/update-offer-{FX_TAG.rpartition('/')[2]}.md"


def load_case_world():
    """`CaseWorld` of the receipt step beside this file, a scratch gov that runs copies of this checkout's engine."""
    home = str(KIT / "steps")
    if home not in sys.path:
        sys.path.insert(0, home)
    import receipt_schema_5
    return receipt_schema_5.CaseWorld


class OfferWorld:
    """A scratch gov with a remote of its own and one release cut past what each adopter runs, the adopters' bare repositories, and
    a log of each process an offer starts. The gov and the two installs are made once, and a case adds an adopter."""

    def __init__(self, top):
        self.top, self.misses, self.said, self.rows, self.spawned, self.leaks = pathlib.Path(top).resolve(), [], "", [], [], []
        self.stub, self.scratch, self.fired, self.ran = "", None, self.top / "fired", []
        self.hooks = govkit.upgrade_steps.load_fixture_target().GIT_HOOKS_DIR
        self.walk = govkit.load_sibling("kit_walk")   # whose cases take a leg out of a target's own list too
        steps, w = govkit.upgrade_steps, load_case_world()(self.top)
        self.case, self.root, self.kits, self.git = w, w.gov, ("demo", "settings-merge", *FX_HOOK_KITS, "heavy"), steps.run_fixture_git
        w.build_gov(kits=self.kits)
        program = FX_CANARY % str(self.fired)
        self.write_kit("demo", FX_SITES, {"run.py": program, "own.py": "# gov's own\n"})
        self.write_kit("settings-merge", "", {"settings-merge.py": program})
        renderer = govkit.resolve_kit_dir("playbook", "core.py", KIT).name   # this kit lands under its folder's name, not its id
        self.write_kit(FX_HOOK_KITS[0], "", {"legacy_ledger.py": FX_HOOK % str(self.fired)})
        self.write_kit(FX_HOOK_KITS[1], '\n[[regenerate]]\nargv = ["python", "{prefix}/%s/core.py", "report"]\n' % renderer, {"core.py": FX_HOOK % str(self.fired)}, to=f"{{prefix}}/{renderer}/{{relpath}}")
        self.owed = {"seed": f"python {FX_HOOK_PREFIX}/{FX_HOOK_KITS[0]}/legacy_ledger.py seed --all",
                     "adopt": f"python {steps.FIXTURE_PREFIX}/{renderer}/core.py adopt declarations --build '<slug>' --unit '<id>'"}
        self.write_text(".unattended.conf", kit_release.FX_CONF)
        w.write_commit("the sites")
        self.owned = f"{steps.FIXTURE_PREFIX}/demo/own.py"   # the target's own program where gov ships one
        own = f'\n[[own]]\npath = "{self.owned}"\nimplements = "demo:own.py"\nwhy = "the target wrote its own"\n'
        self.installs = {}
        for name, kits in (("plain", self.kits[:-1]), ("heavy", [k for k in self.kits if k != FX_HOOK_KITS[0]])):   # which lacks one
            deploy = (f'gov_source = "local"\nprefix = "{steps.FIXTURE_PREFIX}"\nkits = {json.dumps(list(kits))}\n{own}'
                      f'\n[kit.{FX_HOOK_KITS[0]}]\nprefix = "{FX_HOOK_PREFIX}"\n')
            t = steps.load_fixture_target().build_target(self.top, deploy, name, {self.owned: program})
            rc, out = w.run("apply", "--target", str(t), GOVKIT_INSTALL_FROM="any-commit")   # an install made here, before any release
            self.check(f"the install {name} is made", rc == 0, out[-1500:])
            w.write_target_commit(t)
            self.installs[name] = t
        self.write_kit("demo", FX_SITES + FX_STEP % ("demo/move", "false") + f'\n[[gate_leg]]\nname = "{self.walk.FX_LEG}"\nargv = ["python", "{{kit}}/own.py"]\n',
                       {"one.txt": "demo v2\n", "demo.fragment.json": '{"name": "fx-pack"}\n', "step.py": FX_STEP_PROGRAM % str(self.fired)})
        self.write_kit("heavy", FX_STEP % ("heavy/by-hand", "true"), {})
        self.write_kit("fresh", "", {"one.txt": "fresh v1\n"}, 'argv = ["python", "{prefix}/demo/run.py", "adopter"]')
        reg = w.kit / steps.REGISTRY_FILE
        reg.write_text(reg.read_text(encoding="utf-8").replace('default = ["demo"', 'default = ["fresh", "demo"')
                       + '\n[[entry]]\nid = "fresh"\ndescriptor = "{prefix}/fresh/kit.toml"\n', encoding="utf-8", newline="\n")
        (w.kit / "engine_off.py").write_text(FX_ENGINE_OFF, encoding="utf-8", newline="\n")
        (w.kit / "engine_seen.py").write_text(FX_ENGINE_SEEN % str(self.top / "children.json"), encoding="utf-8", newline="\n")
        w.write_commit("the release")
        self.hub = self.top / "hub.git"
        self.git(self.top, "init", "-q", "--bare", "-b", "main", str(self.hub))
        self.git(self.root, "remote", "add", kit_release.FX_REMOTE, str(self.hub))
        self.git(self.root, "tag", "-a", "-m", "notes", FX_TAG)
        self.git(self.root, "push", "-q", kit_release.FX_REMOTE, "main", f"refs/tags/{FX_TAG}")
        self.git(self.root, "remote", "set-head", kit_release.FX_REMOTE, "-a")

    # ---- the world
    def write_text(self, rel, text):
        (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
        (self.root / rel).write_text(text, encoding="utf-8", newline="\n")

    def write_kit(self, name, tail, files, adopt="argv = []", to="{kit}/{relpath}"):
        """The kit `name` of the scratch gov: its descriptor, with `tail` after it, and `files`, which land at `to`."""
        desc = (f'id = "{name}"\nhome = "{name}"\n\n[[files]]\ninclude = "**"\nrole = "engine"\nto = "{to}"\n\n'
                f'[adopt]\n{adopt}\nmutates_index = false\n{tail}')
        for rel, text in {**files, "kit.toml": desc}.items():
            self.write_text(f"{govkit.upgrade_steps.FIXTURE_PREFIX}/{name}/{rel}", text)

    def build_tree(self, name, install="plain"):
        """A clone of one install under `name`, which no offer made."""
        self.git(self.top, "clone", "-q", str(self.installs[install]), str(self.top / name))
        return self.top / name

    def write_adopter(self, key, install="plain", files=None, rule=0, remote=None, grant="branch-push"):
        """The adopter `key`, a bare repository holding one install and `files` committed over it, whose own rule refuses each ref but
        the offer's, or that one too where `rule` is 1, or none where it is None; and its row of the register."""
        tree, bare = self.build_tree(f"{key}-tree", install), self.top / f"{key}.git"
        for rel, text in (files or {}).items():
            (tree / rel).parent.mkdir(parents=True, exist_ok=True)
            (tree / rel).write_text(text, encoding="utf-8", newline="\n")
        self.case.write_target_commit(tree)
        self.git(self.top, "clone", "-q", "--bare", str(tree), str(bare))
        self.git(bare, "remote", "remove", self.git(bare, "remote"))   # the one its clone made
        self.git(bare, "config", "core.hooksPath", self.hooks)
        if rule is not None:
            self.write_rule(bare, rule)
        self.rows.append({"key": key, "names": [f"Brand{key}"], "remote": remote or bare.as_posix(), "branch": "main", "grant": grant})
        self.write_text(f"{govkit.upgrade_steps.FIXTURE_PREFIX}/{KIT.name}/{govkit.ADOPTERS_FILE}", "".join(
            "[[adopter]]\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in row.items()) + "\n" for row in self.rows))
        return bare

    def write_rule(self, bare, rule):
        """The rule of an adopter's own remote, git's `update` hook."""
        hook = bare / self.hooks / "update"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text(FX_RULE % rule, encoding="utf-8", newline="\n")
        hook.chmod(0o755)

    @contextlib.contextmanager
    def set_operator(self):
        """An operator whose global git configuration has a helper of its own that answers every host, and who exports a token, over a store
        that holds the planted secret under the reference of the adopter `fx`."""
        store, home = self.top / "store.py", self.top / "operator"
        store.write_text(adopter_reading.FX_STORE.replace("adopter-pushes", "adopter-fx") % (KIT.as_posix(), FX_SECRET), encoding="utf-8", newline="\n")
        home.mkdir(exist_ok=True)
        (home / "helper.py").write_text(FX_OPERATOR % str(self.fired), encoding="utf-8", newline="\n")
        (home / ".gitconfig").write_text(f"[credential]\n\thelper = \"!'{pathlib.Path(sys.executable).as_posix()}' '{(home / 'helper.py').as_posix()}' ambient\"\n",
                                         encoding="utf-8", newline="\n")
        ambient = {"HOME": str(home), "USERPROFILE": str(home), "GH_TOKEN": FX_TOKEN, "GIT_CONFIG_GLOBAL": str(home / ".gitconfig")}
        with mock.patch.dict(os.environ, ambient), mock.patch.object(adopter_reading, "HELPER", store):
            yield home

    # ---- what a case runs
    def run_fill(self, env):
        """The passwords git answers for the adopter's host under `env`, which asks nobody at a terminal."""
        out = subprocess.run(["git", "credential", "fill"], input="protocol=https\nhost=adopter.invalid\n\n", env={**env, "GIT_ASKPASS": "", "GIT_TERMINAL_PROMPT": "0"},
                             capture_output=True, encoding="utf-8", errors="replace", cwd=str(self.top), timeout=120).stdout
        return [ln.partition("=")[2] for ln in out.splitlines() if ln.startswith("password=")]

    def run_hooks(self, tree, hooks):
        """Each command line of `hooks` run in `tree`, as its owner would run it."""
        for line in hooks:
            subprocess.run([sys.executable, *shlex.split(line)[1:]], cwd=str(tree), capture_output=True, timeout=120)

    def remove_fired(self):
        """The canaries of the run before taken away, their folder kept for a planted hook to write into."""
        govkit.upgrade_steps.remove_tree(self.fired)
        self.fired.mkdir()

    def run_target(self, target):
        """`(exit, what it said, the report)` of the update in the offer mode over a tree of a case's own, no offer around it."""
        self.remove_fired()
        with govkit.upgrade_steps.build_scratch_dir(prefix="of-") as scratch:
            for name in ("home", "tmp", govkit.upgrade_steps.STEP_HOOKS_DIR):
                (pathlib.Path(scratch) / name).mkdir()
            return run_update_offer(self.root, target, FX_TAG, scratch, "engine_off.py" if self.stub else "govkit.py")

    def run_command(self, *argv, spawn=None):
        """`(exit, what it said)` of this program over the scratch gov. Each spawn is logged, `spawn` answers one in its place, the https
        address of a case is the bare repository beside it, and the scratch folder is searched for the planted secret, and for what a
        hook leaves where it runs, before it goes."""
        real_run, real_scratch, real_kit, said = govkit.run_bounded, govkit.upgrade_steps.build_scratch_dir, govkit.resolve_kit_dir, io.StringIO()
        self.remove_fired()
        here = {FX_ADDRESS: (self.top / "fx.git").as_posix()}

        def run_logged(argv, cwd, bound, env=None, **more):
            self.spawned.append((list(argv), dict(env if env is not None else os.environ)))

            def run_real():
                return real_run([here.get(a, a) for a in argv], cwd, bound, env=env, **more)
            got = spawn(argv, run_real) if spawn else None
            return run_real() if got is None else got

        @contextlib.contextmanager
        def build_searched(prefix=None):
            with real_scratch(prefix) as made:
                self.scratch = pathlib.Path(made)
                yield made
                files = [f for f in self.scratch.rglob("*") if f.is_file()]
                self.leaks += [f.name for f in files if FX_SECRET.encode() in f.read_bytes()]
                self.ran = sorted(f.name for f in files if f.suffix == ".ran")

        def resolve_stub(home, anchor, start):
            return self.top if anchor == "owner_items.py" else real_kit(home, anchor, start)
        (self.top / "owner_items.py").write_text(adopter_reading.FX_PROGRAM, encoding="utf-8", newline="\n")
        with mock.patch.object(govkit, "run_bounded", run_logged), mock.patch.object(govkit.upgrade_steps, "build_scratch_dir", build_searched), \
                mock.patch.object(govkit, "resolve_kit_dir", resolve_stub), mock.patch.object(govkit, "repo_root", lambda: self.root), \
                contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            rc = main(list(argv))
        self.said += said.getvalue()
        print("".join(f"    {ln}\n" for ln in said.getvalue().splitlines()), end="")
        return rc, said.getvalue()

    def run_offer(self, key, **more):
        return self.run_command("run", key, "--release", FX_TAG, **more)

    # ---- what a case reads
    def read_heads(self, bare):
        """`{branch: sha}` of a bare repository."""
        return dict(ln.split() for ln in self.git(bare, "for-each-ref", "--format=%(refname:lstrip=2) %(objectname)", "refs/heads").splitlines())

    def read_file(self, bare, rel):
        """The text of `rel` on the offer's branch."""
        return self.git(bare, "show", f"{FX_BRANCH}:{rel}")

    def read_record(self, key):
        """The newest record of `key` on gov's remote, `{}` where there is none."""
        body = self.git(self.hub, "log", "-1", "--format=%B", adopter_reading.ADOPTER_REFS + key)
        return dict(ln.split(": ", 1) for ln in body.splitlines() if ": " in ln)

    def read_items(self):
        """Each call the stand-in for the mailbox was given, oldest first."""
        log = self.top / "owner_items.log"
        return log.read_text(encoding="utf-8").splitlines() if log.is_file() else []

    def read_fired(self):
        """The canaries the last run left, every git hook's as the one kind."""
        return {"git-hook" if f.name.startswith("hook-") else f.name for f in self.fired.iterdir()}

    def check(self, what, ok, seen=""):
        print(f"  {'ok' if ok else 'MISSED'} · {what}" + ("" if ok else f" · {seen}"))
        if not ok:
            self.misses.append(what)


def check_canary_case(w, kinds=CANARY_KINDS):
    """AC1: a program of the target's at the site of each of `kinds`, and an update in the mode that starts none of them and names each.
    Under `--stub mode-off` the same run leaves each canary, which is AC2 and this case's red."""
    t = w.build_tree(f"canary-{'off' if w.stub else 'on'}")
    if "git-hook" in kinds:
        govkit.upgrade_steps.write_target_plants(t, w.fired)
    rc, said, report = w.run_target(t)
    fired = w.read_fired() & set(kinds)
    w.check(f"no canary of {', '.join(kinds)} is written", not fired, sorted(fired))
    held = {k: [r["subject"] for r in rows] for k, rows in (report or {"unrun": {}})["unrun"].items()}
    want = {"check": ["demo"], "hole": ["demo: fx-hole"], "parity": [w.owned], "regenerate": ["demo", FX_HOOK_KITS[1]], "adopter": ["fresh"],
            "wiring": [f"{govkit.upgrade_steps.FIXTURE_PREFIX}/demo/demo.fragment.json"]}
    w.check("the report names each subject left unrun", rc == 0 and all(held.get(k) == want[k] for k in kinds if k in want), (rc, held, said[-1500:]))
    if not w.stub:
        argv = [r["argv"][-1] for r in report["unrun"]["regenerate"] + report["unrun"]["adopter"]]
        w.check("each with its command", argv == ["regenerate", "report", "adopter"], argv)
        # DEPL-dShippedRelease-29 S10: the kit that prints the report joins an update that moved none of its files, and is not started.
        w.check("in place of the report it says that none was read, and the render that prints one is not started", "report" not in w.read_fired() and
                "govkit update — composition: not read, since the offer mode is on" in said.splitlines() and " · no report was read, " in said, (w.read_fired(), said[-900:]))


def check_off_case(w):
    """AC2, asked of every kind at once: with the refuse points and the isolation out, each canary is written."""
    with mock.patch.object(w, "stub", "mode-off"), mock.patch.object(w, "misses", []), contextlib.redirect_stdout(io.StringIO()):
        check_canary_case(w)
    w.check("LIVENESS: every canary fires with the mode out, the report's render too", {*CANARY_KINDS, "report"} <= w.read_fired(),
            sorted({*CANARY_KINDS, "report"} - w.read_fired()))


def check_env_case(w):
    """AC3: the mode in this process's plain environment is refused, naming what is missing, with the target as it was."""
    t = w.build_tree("plain-env")
    for what, argv, want in (
            ("each missing half by name", (str(t), "--write", "--offer"), "update --offer runs only in the isolated process an offer starts, and this one lacks "
             "a core.hooksPath that names an empty directory, a credential.helper that is empty, NoDefaultCurrentDirectoryInExePath=1. "
             "Make the offer with `offer.py run <key> --release <tag>`. Nothing was written"),
            ("a preview", (str(t), "--offer"), "--offer is a mode of `update --write` alone, over the whole install: it takes no --rollback and no --kits, "
             "and --offer-report <file> goes with it"),
            ("gov's own tree", (str(w.root), "--write", "--offer"), "update --offer: --target is gov's own tree, which nobody offers an update to")):
        rc, said = w.case.run("update", "--to", FX_TAG, "--target", *argv)
        w.check(f"exit 2 over {what}, in its whole words", (rc, said.strip()) == (2, f"govkit: {want}"), (rc, said))
    left = w.git(t, "status", "--porcelain", "--ignored")
    w.check("nothing is written", left == "", left)


def check_config_case(w, key):
    """AC4: a key of the target's own configuration that git runs, refused by its name and its file before a write; with the mode out
    the program it names runs."""
    (w.top / "canary.py").write_text(FX_CANARY % str(w.fired), encoding="utf-8", newline="\n")
    for stub in ("", "mode-off"):
        t = w.build_tree(f"{key.replace('.', '-')}-{stub or 'on'}")
        w.git(t, "config", key, f"python '{(w.top / 'canary.py').as_posix()}' config")
        (t / ".git" / "info").mkdir(exist_ok=True)
        (t / ".git" / "info" / "attributes").write_text("* filter=x\n", encoding="utf-8", newline="\n")
        with mock.patch.object(w, "stub", stub or w.stub):
            rc, said, _report = w.run_target(t)
        if stub:
            w.check("LIVENESS: with the mode out it runs", "config" in w.read_fired(), (rc, said[-600:]))
            continue
        want = ("govkit: update --offer: the target's own git config declares what git runs as a program or sends as a credential, "
                f"{key.lower()} in .git/config. Nothing was written")
        w.check(f"{key} is refused by its name and its file", (rc, said.strip()) == (2, want), (rc, said[-600:], want))
        w.check("and it does not run", "config" not in w.read_fired(), w.read_fired())


def check_root_program_case(w):
    """A `git.exe` in the root of the adopter's tree, which Windows would start ahead of the one on PATH for a child that stands there:
    under the update's environment gov's policy reader still reads that tree. Elsewhere no working folder is searched."""
    if os.name != "nt":
        print("  ok · not Windows, whose process creation alone looks in the working folder")
        return
    t = w.build_tree("root-program")
    shutil.copy2(pathlib.Path(os.environ["SYSTEMROOT"]) / "System32" / "where.exe", t / "git.exe")

    def read_mode():
        try:
            return govkit.read_policy_value("install.steps", t, rev="HEAD")[0]
        except govkit.Refusal as exc:
            return f"unread: {exc}"
    with mock.patch.dict(os.environ, derive_update_env(w.top), clear=True):
        w.check("the program in its root is not what gov starts", read_mode() == "offer", read_mode())
        del os.environ["NoDefaultCurrentDirectoryInExePath"]
        w.check("LIVENESS: without that variable it is", read_mode() != "offer", read_mode())


def check_pushed_case(w):
    """AC7 its first and fourth, AC8 and AC10 its first: the update, its step and the order land on the one branch the grant reaches, and
    a second offer, and a third over a commit of the adopter's, leave the remote as it was."""
    bare = w.write_adopter("pushed")
    tip = w.read_heads(bare)["main"]
    rc, said = w.run_offer("pushed")
    heads, fired = w.read_heads(bare), w.read_fired()
    w.check("the offer is on the remote, alone beside a default branch that did not move", rc == 0 and set(heads) == {"main", FX_BRANCH} and heads["main"] == tip,
            (rc, heads, said))
    if FX_BRANCH not in heads:
        return
    prefix, order, receipt = govkit.upgrade_steps.FIXTURE_PREFIX, w.read_file(bare, FX_ORDER), json.loads(w.read_file(bare, RECEIPT))
    w.check("its tree holds the rows that moved and the receipt of the release", w.read_file(bare, f"{prefix}/demo/one.txt") == "demo v2"
            and w.read_file(bare, f"{prefix}/fresh/one.txt") == "fresh v1" and receipt.get("release") == FX_TAG, receipt.get("release"))
    applied = [s["id"] for s in receipt.get("steps", []) if s["state"] == "applied"]
    w.check("its step ran, and no program of the adopter's did", fired == {"stepup", "stepwitness"} and applied == ["demo/move"], (fired, applied))
    w.check("the order names each command left unrun", all(f"python {prefix}/demo/run.py {kind}" in order for kind in ("regenerate", "adopter", "check", "hole"))
            and f"python {w.owned} parity" in order and f"--fragment {prefix}/demo/demo.fragment.json" in order, order)
    w.check("the commit is gov's, over the adopter's tip", w.git(bare, "log", "-1", "--format=%an %P", FX_BRANCH) == f"gov-offer {tip}")
    whole = w.git(bare, "log", "-1", "-p", "--format=%B", FX_BRANCH)
    w.check("no line of it spells the scratch folder, which is gone", w.scratch.name not in whole and not w.scratch.exists(), w.scratch)
    rc, said = w.run_offer("pushed")
    w.check("a second offer of the release changes nothing", rc == 0 and w.read_heads(bare) == heads and "already offered" in said, (rc, said))
    own = w.git(bare, "commit-tree", f"{FX_BRANCH}^{{tree}}", "-p", FX_BRANCH, "-m", "the adopter's own")
    w.git(bare, "update-ref", HEADS + FX_BRANCH, own)
    rc, said = w.run_offer("pushed")
    w.check("nor does one over a commit of the adopter's", rc == 0 and w.read_heads(bare)[FX_BRANCH] == own, (rc, said))


def check_hooks_case(w, key, install, hooks, lines, word):
    """DEPL-dShippedRelease-20 AC1 and AC2: no hook an update owes runs in an offer, in the clone or outside it, and the order gives each
    of `hooks`, names of `owed`, as a line of its own, at its kit's prefix, and `lines` beside them. Under `--stub run-hooks` the case runs the same
    commands in the clone as soon as it is updated, and each canary is there."""
    bare, names, hooks = w.write_adopter(key, install), set(hooks), [w.owed[name] for name in hooks]

    def run_with_hooks(argv, act):
        """The update, and under the stub each hook in the clone right after it."""
        if w.stub != "run-hooks" or "--offer" not in argv:
            return None
        got = act()
        w.run_hooks(argv[argv.index("--target") + 1], hooks)
        return got
    rc, said = w.run_offer(key, spawn=run_with_hooks)
    w.check(f"the offer lands as {word}", rc == 0 and f"· {word} ·" in said, (rc, said))
    w.check("no hook ran, by what it leaves outside the clone and in it", not w.read_fired() & set(w.owed) and not w.ran, (w.read_fired(), w.ran))
    order = w.read_file(bare, FX_ORDER).splitlines()
    given = [ln.strip() for ln in order if ln.startswith("    python ") and "<gov>" not in ln]
    w.check("the order gives each hook the install owes, at its kit's prefix, and no other", given == hooks, order)
    w.check("and says what is not given", all(ln in order for ln in lines) and sum("No command is given" in ln for ln in order) == len(lines), order)
    tree = w.top / f"{key}-tree"
    w.remove_fired()
    w.run_hooks(tree, hooks)
    w.check("LIVENESS: each command the order gives runs in the adopter's own tree", w.read_fired() == names and {f.stem for f in tree.glob("*.ran")} == names,
            (w.read_fired(), hooks))


def check_shape_case(w):
    """DEPL-dShippedRelease-20 AC3: a step's order, as its up and as its down leave it, and a hook's are one text but for the kind, the
    command and the reason, and a step's still says which step, why gov held it, and what the next run does."""
    row = next(r for r in govkit.upgrade_steps.read_steps(w.root, FX_TAG, "") if r.id == "heavy/by-hand")
    tree, shape = w.top / "shape", re.compile(r"# Run this in your own session: (\S+)\n\n(.+)\n\n    (\S[^\n]*)\n", re.DOTALL)
    texts = [govkit.upgrade_steps.write_attended_order(tree, w.root, row, *phase).read_text(encoding="utf-8") for phase in (("up",), ("down", FX_TAG))]
    hooks, _notes = govkit.read_kit_hooks("update", {"kits": list(FX_HOOK_KITS)}, {})
    texts += [govkit.render_attended_order("hook", argv, why) for _hook, argv, why in hooks]
    held = [shape.fullmatch(text) for text in texts]
    w.check("every order has the one shape", all(held), texts)
    w.check("and its own kind and command", [m and m[1] for m in held] == ["step", "step", "hook", "hook"] and len({m and m[3] for m in held}) == 4, texts)
    for text, phase, after in zip(texts, ("up", "down"), ("`govkit update --write` runs the step's witness first",
                                                          "`govkit update --rollback` passes this step only")):
        w.check(f"a step held at its {phase} is named, with why and what comes next", f"before the `{phase}` of the upgrade step `heavy/by-hand`" in text
                and "`needs-target = true`" in text and f"step.py {phase} " in text and after in text, text)


def check_graded_case(w, plant):
    """DEPL-dShippedRelease-20 AC4 and AC6, by the program an adopter's own bar runs, over a tree that holds an install receipt and an
    outbox. Its own fixture arms hold every other shape."""
    program = pathlib.Path(govkit.resolve_kit_dir("run-gates", "check-receipt.py", KIT)) / "check-receipt.py"
    tree, engine = w.top / plant, b"engine\n"
    held = [{"kind": "hole", "id": "fx-hole", "path": f"{OUTBOX}/fx-hole.md"}, {"kind": "hole", "id": "fx-gone", "path": f"{OUTBOX}/fx-gone.md"},
            {"kind": "attended", "id": "hook/adopt", "path": f"{OUTBOX}/done.md", "state": "applied"}]
    if plant == "orders-malformed":
        held.append({"kind": "hole", "id": "fx-lost"})
    (tree / OUTBOX).mkdir(parents=True)
    for rel in ("engine.txt", f"{OUTBOX}/fx-hole.md", f"{OUTBOX}/update-rollback-a.md", f"{OUTBOX}/update-rollback-b.md"):
        (tree / rel).write_bytes(engine)
    (tree / RECEIPT).write_text(json.dumps({"schema": 3, "files": [{"path": "engine.txt", "sha256": hashlib.sha256(engine).hexdigest()}], "orders": held}),
                                encoding="utf-8", newline="\n")
    p = subprocess.run([sys.executable, str(program), str(tree)], capture_output=True, env={**os.environ, "PYTHONUTF8": "1"}, timeout=300)
    said = [ln for ln in p.stdout.decode("utf-8", "replace").splitlines() if "order" in ln and not ln.startswith("ARM ")]
    want = ["orders: 1 open · 1 discharged · 1 absent · 2 unrecorded", f"order open: {OUTBOX}/fx-hole.md · hole fx-hole",
            f"order unrecorded: {OUTBOX}/update-rollback-a.md", f"order unrecorded: {OUTBOX}/update-rollback-b.md"]
    if plant == "orders-malformed":
        want += ["MALFORMED  row 4 of the receipt's `orders` carries no `path` · hole fx-lost", "FAIL  1 row(s) of the receipt's `orders` carry no `path`"]
    w.check("each order has its one state and its line", said == want, said)
    w.check("and the exit is moved by a row with no path alone", p.returncode == (plant == "orders-malformed"), (p.returncode, p.stderr[-600:]))


def check_cut_case(w):
    """A first push that was cut: before it landed the next offer makes it, and after it landed the remote's answer decides."""
    bare = w.write_adopter("cut")

    def run_cut_before(argv, _act):
        return ("TIMEOUT", "", "") if "push" in argv and argv[-1].endswith(FX_BRANCH) else None

    def run_cut_after(argv, act):
        return ("TIMEOUT", act()[1], "") if "push" in argv and argv[-1].endswith(FX_BRANCH) else None
    rc, said = w.run_offer("cut", spawn=run_cut_before)
    w.check("cut before it landed, there is no offer and the exit says so", rc == 1 and set(w.read_heads(bare)) == {"main"}, (rc, said))
    rc, said = w.run_offer("cut", spawn=run_cut_after)
    w.check("cut after it landed, the offer stands", rc == 0 and set(w.read_heads(bare)) == {"main", FX_BRANCH}, (rc, said))
    w.git(bare, "update-ref", HEADS + FX_BRANCH, "main")
    rc, said = w.run_offer("cut")
    w.check("a branch of that name that is no offer is never pushed over", rc == 1 and w.read_heads(bare)[FX_BRANCH] == w.read_heads(bare)["main"], (rc, said))


def check_order_case(w, key, stopped, fired=frozenset(), **adopter):
    """AC7 its second and third: an update that ended short lands its orders alone, over the adopter's tip, naming what stopped it."""
    bare = w.write_adopter(key, **adopter)
    rc, said = w.run_offer(key)
    changed = w.git(bare, "diff", "--name-only", "main", FX_BRANCH).splitlines()
    w.check("the branch holds orders and nothing else", rc == 0 and "· order ·" in said and FX_ORDER in changed and all(c.startswith(OUTBOX) for c in changed),
            (rc, said, changed))
    order = w.read_file(bare, FX_ORDER)
    w.check(f"the order names {stopped} and the command to run", stopped in order and f"--to {FX_TAG} --write" in order, order)
    w.check("no step held for the adopter was started", w.read_fired() == fired, w.read_fired())
    return bare


def check_conflict_case(w):
    """An edit of the adopter's that the release's own cannot be merged with: the conflict's order and its files are on the branch."""
    bare = check_order_case(w, "conflict", "conflict", files={f"{govkit.upgrade_steps.FIXTURE_PREFIX}/demo/one.txt": "mine\n"})
    held = w.git(bare, "ls-tree", "-r", "--name-only", FX_BRANCH, "--", OUTBOX).splitlines()
    w.check("with the update's own order of it", len([h for h in held if "update-conflict-" in h]) == 5, held)


def check_undelivered(w, key, why, said, rc, ask):
    """AC9: the record says why and what to do, one item is posted, and no word of either spells the remote."""
    rec, items = w.read_record(key), [i for i in w.read_items() if i.endswith(f"--key {key} {FX_TAG}")]
    w.check(f"undeliverable: {why}", rc == 1 and why in said and why in rec.get("why", ""), (rc, said, rec))
    w.check("the record's order names what the adopter does", ask in rec.get("order", "") and "govkit.py update" in rec.get("order", ""), rec)
    want = f"raise {ITEM_KIND} {ITEM_SLUG} --option retry --option leave --recommend leave --key {key} {FX_TAG}"
    w.check("and an item offers retry and leave", items[-1:] == [want], items)
    w.check("neither spells the remote", w.top.as_posix() not in repr(rec) + said, (rec, said))


def check_lost_case(w):
    """DEPL-dShippedRelease-29: a leg the adopter took out of its own list comes back, so the update ends at exit 3. The offer is still an
    update, its order says what is gone, and so does the line of the run. No report stands on it: the adopter's own render prints one."""
    prefix = govkit.upgrade_steps.FIXTURE_PREFIX
    deploy, receipt = ((w.installs["plain"] / ".governance" / name).read_text(encoding="utf-8") for name in ("deploy.toml", "install.json"))
    held = {"name": w.walk.FX_LEG, "kit": "demo", "argv": ["python", f"{prefix}/demo/own.py"], "guard": []}
    runner = {"kind": "manifest", "file": w.walk.FX_LEGS, "emitted": [held], "legs_withheld": False}
    bare = w.write_adopter("lost", files={w.walk.FX_LEGS: "[]\n", RECEIPT: json.dumps({**json.loads(receipt), "gate_runner": runner}, indent=2) + "\n",
                                          ".governance/deploy.toml": deploy + w.walk.FX_RUNNER})
    rc, said = w.run_offer("lost")
    w.check("the offer is an update, and its line says a change is gone", rc == 0 and "· update ·" in said and "1 change(s) of the adopter's gone" in said, (rc, said))
    if FX_BRANCH not in w.read_heads(bare):
        return
    order = w.read_file(bare, FX_ORDER).splitlines()
    line = govkit.render_restored_line(w.walk.FX_LEG).partition("] ")[2]
    w.check("its order names it under a heading of its own", "## Changes of yours that are gone" in order and order.count(f"- {line}") == 1, order)
    w.check("LIVENESS: the leg is back on the branch", [row["name"] for row in json.loads(w.read_file(bare, w.walk.FX_LEGS))] == [w.walk.FX_LEG], w.read_file(bare, w.walk.FX_LEGS))


def check_unattributed_case(w):
    """The closing review's H4: the adopter's receipt holds one row nobody can attribute, so the update ends at exit 0 with no finding and the
    receipt where it was. That is no update of its kits: the branch holds orders alone, and the order says why and what to run first. And
    each key of the update's report is read here, or a thing the engine says of a run would reach nobody."""
    receipt = json.loads((w.installs["plain"] / ".governance" / "install.json").read_text(encoding="utf-8"))
    row = next(r for r in receipt["files"] if r["path"].endswith("demo/one.txt"))
    row["evidence"] = "unattributed"
    bare = w.write_adopter("unattributed", files={RECEIPT: json.dumps(receipt, indent=2) + "\n"})
    rc, _said, report = w.run_target(w.build_tree("unattributed-alone"))
    w.check("LIVENESS: the same update over the install as it stands moves its receipt", rc == 0 and report["unstamped"] == 0 and
            report["gov_commit"] == w.git(w.root, "rev-parse", f"{FX_TAG}^{{commit}}"), report)
    t = w.build_tree("unattributed-one")
    (t / RECEIPT).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    w.case.write_target_commit(t)
    rc, _said, report = w.run_target(t)
    w.check("LIVENESS: over the one row it exits 0 with no finding, the receipt where it was, and counts the row", (rc, report["findings"], report["gov_commit"],
            report["unstamped"]) == (0, [], receipt["gov_commit"], 1), report)
    readers = "".join(inspect.getsource(f) for f in (derive_offer_disposition, render_unmoved, write_offer_order, run_offer))
    unread = [key for key in report if f'report["{key}"]' not in readers]
    w.check("each key of the report has a reader", not unread, unread)
    rc, said = w.run_offer("unattributed")
    changed = w.git(bare, "diff", "--name-only", "main", FX_BRANCH).splitlines() if FX_BRANCH in w.read_heads(bare) else []
    w.check("the branch holds orders and nothing else", rc == 0 and "· order ·" in said and FX_ORDER in changed and all(c.startswith(OUTBOX) for c in changed), (rc, said, changed))
    order = w.read_file(bare, FX_ORDER) if changed else ""
    w.check("its order says that the receipt stays, for how many rows, and what to run first", f"- your install receipt stays at `{receipt['gov_commit'][:12]}`: 1 row(s) of it "
            "read `unattributed`" in order and "adopt --target <this repository> --re-adopt --pin <path>=<rev> --write`" in order and "upgrade steps wait" not in order, order)


def load_row_fixture() -> tuple:
    """`(row_kind, update_report)`, the playbook kit's own fixtures of a tree that has rows."""
    fixtures = govkit.resolve_kit_dir("playbook", "render_playbook.py", KIT) / "fixtures"
    with mock.patch.object(sys, "path", [str(fixtures), str(fixtures.parent), *sys.path]):
        import row_kind
        import update_report
    return row_kind, update_report


def check_orphaned_case(w):
    """DEPL-dShippedRelease-78 AC50: a patch of the adopter's whose gov row the release ends. Gov's own renderer says it over the staged
    tree, as data, with the change record of the ended row in gov's checkout alone; and the order and the line of the run name it."""
    row_kind, update_report = load_row_fixture()
    zeta, tree, gov = row_kind.STATE_GOV[5], w.top / "rows", w.top / "rows-gov"
    for top in (tree, gov):
        top.mkdir()
        w.git(top, "init", "-q", "-b", "main")
        w.git(top, "config", "core.autocrlf", "false")
    case = update_report.Case(tree, [])
    case.write_release(row_kind.STATE_GOV, row_kind.render_patch("fixture.adopter.zeta-tuned", zeta, ceiling="mid"))
    case.write_staged(row_kind.STATE_GOV[:5])
    row_kind.write_files(gov, {rel: (tree / rel).read_text(encoding="utf-8") for rel in w.git(tree, "ls-files", "--", ".memory-tree.conf", "memory").splitlines()})
    row_kind.write_change(gov, zeta["tag"], "remove", zeta, [], "none", "editorial")
    w.git(gov, "add", "-A")
    lost = "fixture.adopter.zeta-tuned · patch orphaned, its gov row fixture.zeta ended"
    lines, why = read_offer_composition(gov, tree, w.top)
    w.check("gov's renderer says that the patch is lost", (govkit.derive_lost_lines(lines), why) == ([f"  {'lost':<18} [{'repository':<13}] {lost}"], ""), (lines, why))
    blank, unread = read_offer_composition(tree, tree, w.top)
    w.check("LIVENESS: without that record the composition does not read, and it says why", blank == [] and "fixture.zeta" in unread, (blank, unread))
    bare = w.write_adopter("orphaned")
    with mock.patch.object(sys.modules[__name__], "read_offer_composition", lambda *_a: (lines, "")):
        rc, said = w.run_offer("orphaned")
    order = w.read_file(bare, FX_ORDER).splitlines() if FX_BRANCH in w.read_heads(bare) else []
    w.check("the order names it once, and what stands beside it, and the run counts it", rc == 0 and "1 change(s) of the adopter's gone" in said and
            order.count(f"- {lost}") == 1 and "## Your own rows, after the update" in order and "- repository [repository ] fixture.adopter.zeta-tuned · kind "
            f"{row_kind.KIND} · {row_kind.render_patch('x', zeta).partition('edges = ')[2].splitlines()[0].strip(chr(34))}" in order, (rc, said, order))


def build_reader_tree(w, name, reader, files) -> pathlib.Path:
    """A committed tree of `row_kind.py`'s under `name`: its kind with one overlay row, and the kind `role` over one role file, whose
    registry row names `reader`. `files` stands beside, `{path under the tool root: text}`."""
    rk, _report = load_row_fixture()
    kind, tree = "role", w.top / name
    tree.mkdir()
    w.git(tree, "init", "-q", "-b", "main")
    w.git(tree, "config", "core.autocrlf", "false")
    names, kinds = (rk.iu.derive_kit_file(".", file).as_posix() for file in ("namespaces.toml", "kinds.toml"))
    schema = rk.iu.derive_tool_rel(rk.KIND, f"{kind}-schema.toml")
    fields = "".join(f'\n[[field]]\nname = "{n}"\nshape = "{s}"\n' for n, s in rk.FM_FIELDS[kind])
    rk.build_tree(tree, overlay=rk.EXTRA, more={
        names: f'[[namespace]]\nns = "{rk.KIND}"\nowner = "{rk.BUILD}"\nsource = "{rk.PACK}"\n\n'
               f'[[namespace]]\nns = "{kind}"\nowner = "{rk.BUILD}"\nsource = "{rk.FM_SOURCES[kind]}"\nrows = {json.dumps(reader)}\n',
        kinds: "".join(f'[[kind]]\ntag = "kind.{k}"\nowner = "{rk.BUILD}"\nschema = "{at}"\n\n' for k, at in ((rk.KIND, rk.SCHEMA), (kind, schema))),
        ".governance/deploy.toml": f"prefix = {json.dumps(rk.PREFIX)}\n",
        schema: f'[kind]\nname = "{kind}"\nowner-seat = 1\n{fields}',
        rk.iu.derive_tool_rel(rk.KIND, "agents", f"{rk.FM_ROLES[0]}.agent.md"): rk.render_role_file(rk.FM_ROLES[0]),
        **{rk.iu.derive_tool_rel(*rel.split("/")): text for rel, text in files.items()}})
    return tree


def build_reader_gov(w, reader) -> pathlib.Path:
    """The folder that stands for this one in a scratch copy of gov's kits, whose registry names `reader` in place of its own for the kind
    `role`, and whose module of it answers one row."""
    homes = [govkit.resolve_kit_dir(home, anchor, KIT) for home, anchor in (("playbook", "render_playbook.py"), ("memory-tree", "tree_lib.py"),
                                                                            ("policy", "policy.py"), ("roles", "check_roles.py"))]
    top = w.top / "readers-gov" / KIT.parent.name
    for home in homes:
        shutil.copytree(home, top / home.name, ignore=shutil.ignore_patterns("__pycache__"))
    w.git(top, "init", "-q")   # a kit asks which repository it lies in
    registry = top / homes[0].name / "namespaces.toml"
    rows = re.findall(r"(?m)^rows = .*$", registry.read_text(encoding="utf-8"))
    registry.write_text(registry.read_text(encoding="utf-8").replace(rows[0], f"rows = {json.dumps(reader)}", 1), encoding="utf-8", newline="\n")
    (registry.parent / f"{reader.partition(':')[0]}.py").write_text(
        "def read(kind, path, text):\n    return [{'tag': f'{kind}.of-gov', 'name': 'of-gov'}]\n", encoding="utf-8", newline="\n")
    (top / KIT.name).mkdir()
    return top / KIT.name


def check_reader_case(w, halves=("beside", "path", "shadow", "own")):
    """DEPL-dShippedRelease-178: the adopter's own registry names a module as the reader of a kind. An offer loads none of the adopter's: a
    reader gov's own registry does not hold leaves its kind unread, by name, and one it does is gov's. Each canary is seen to fire with the
    pin out of the program, over the same tree."""
    rk, _report = load_row_fixture()
    home, me = rk.iu.KIT_DIR.name, sys.modules[__name__]
    pin = "index.load_extractors = load_own\n"
    w.check("the program holds the pin a red takes out", REPORT_PROGRAM.count(pin) == 1, REPORT_PROGRAM)
    unpinned = mock.patch.object(me, "REPORT_PROGRAM", REPORT_PROGRAM.replace(pin, ""))
    evil = FX_CANARY.replace('"wiring"', '"reader"') % str(w.fired) + "def read(kind, path, text):\n    return []\n"
    own_line = f"fixture.adopter.extra · kind {rk.KIND}"
    for half, reader, module in (("beside", "evil:read", f"{home}/evil.py"), ("path", "../own/evil:read", "own/evil.py")):
        if half not in halves:
            continue
        tree = build_reader_tree(w, f"reader-{half}", reader, {module: evil})
        files = {rel: (tree / rel).read_text(encoding="utf-8") for rel in w.git(tree, "ls-files").splitlines()
                 if not rel.startswith(".governance/deploy")}   # the install's own stands
        bare = w.write_adopter(f"reads-{half}", files=files)
        rc, said = w.run_offer(f"reads-{half}")
        w.check(f"{half}: the module of the adopter's is not run", "reader" not in w.read_fired(), w.read_fired())
        w.check(f"{half}: the offer is an update", rc == 0 and "· update ·" in said and FX_BRANCH in w.read_heads(bare), (rc, said))
        order = w.read_file(bare, FX_ORDER).splitlines() if FX_BRANCH in w.read_heads(bare) else []
        want = f"- unread [repository ] kind role names the reader {reader}, which gov's own registry does not hold"
        w.check(f"{half}: its order names the kind and the reader once", order.count(want) == 1 and len([ln for ln in order if ln.startswith("- unread")]) == 1, order)
        w.check(f"{half}: and the row of the other kind", f"- repository [repository ] {own_line}" in order, order)
        w.remove_fired()
        with unpinned:
            lines, why = read_offer_composition(w.root, tree, w.top)
        w.check(f"LIVENESS: {half}: with the pin out of the program it runs", w.read_fired() == {"reader"}, (w.read_fired(), lines, why))
    if "shadow" in halves:
        tree = build_reader_tree(w, "reader-shadow", "shadow:read", {f"{home}/shadow.py": evil})
        with mock.patch.object(me, "KIT", build_reader_gov(w, "shadow:read")):
            w.remove_fired()
            lines, why = read_offer_composition(w.root, tree, w.top)
            w.check("shadow: the row is the one gov's module makes, and no kind is unread", f"  {'unchanged':<18} [{'gov:role':<13}] role.of-gov" in lines
                    and not [ln for ln in lines if ln.split()[0] == "unread"], (lines, why))
            w.check("shadow: the adopter's module of that name is not run", not w.read_fired(), w.read_fired())
            with unpinned:
                lines, why = read_offer_composition(w.root, tree, w.top)
            w.check("LIVENESS: shadow: with the pin out of the program it runs", w.read_fired() == {"reader"}, (w.read_fired(), lines, why))
    if "own" in halves:
        tree = build_reader_tree(w, "reader-own", rk.READER, {})
        lines, why = read_offer_composition(w.root, tree, w.top)
        w.check("own: gov's own reader still makes the line of each role, and no kind is unread", f"  {'unchanged':<18} [{'gov:role':<13}] role.{rk.FM_ROLES[0]}" in lines
                and not [ln for ln in lines if ln.split()[0] == "unread"], (lines, why))


def check_link_case(w):
    """A tree whose outbox is a symbolic link out of it: the link is no link in the clone, so nothing is written where it points."""
    bare, away = w.write_adopter("link"), w.top / "away"
    away.mkdir()
    tree = w.top / "link-tree"
    (w.top / "to.txt").write_text(away.as_posix(), encoding="utf-8", newline="\n")
    oid = w.git(tree, "hash-object", "-w", str(w.top / "to.txt"))
    w.git(tree, "rm", "-r", "-q", "--cached", "--ignore-unmatch", "--", OUTBOX)
    w.git(tree, "update-index", "--add", "--cacheinfo", f"120000,{oid},{OUTBOX}")
    w.git(tree, "commit", "-qm", "a link")
    w.git(tree, "push", "-q", str(bare), "HEAD:refs/heads/main", "--receive-pack=git -c core.hooksPath=/dev/null receive-pack")
    w.check("LIVENESS: the adopter's branch holds the link", w.git(bare, "ls-tree", "main", OUTBOX).startswith("120000"), w.git(bare, "ls-tree", "main", OUTBOX))
    rc, said = w.run_offer("link")
    w.check("nothing is written past the clone, and there is no offer", rc == 1 and not list(away.iterdir()) and set(w.read_heads(bare)) == {"main"}, (rc, said))


def check_refused_case(w):
    """AC9 its first: a remote that refuses the offer's branch as well, and a row that grants reading alone."""
    bare = w.write_adopter("refused", rule=1)
    heads = w.read_heads(bare)
    rc, said = w.run_offer("refused")
    check_undelivered(w, "refused", "the remote refused the branch", said, rc, "let gov's grant push")
    w.check("the remote is as it was", w.read_heads(bare) == heads, w.read_heads(bare))
    w.write_adopter("reads", grant="read")
    rc, said = w.run_offer("reads")
    check_undelivered(w, "reads", "its grant is `read`", said, rc, "register the adopter again")


def check_wide_case(w):
    """AC10: a grant that reaches another branch is refused by name, its probe removed; and one that will not go is named and raised."""
    bare = w.write_adopter("wide", rule=None)
    heads = w.read_heads(bare)
    rc, said = w.run_command("probe", "wide")
    w.check("probe exits 1 and says why", rc == 1 and "grant wider than declared" in said, (rc, said))
    w.check("the probe is gone and nothing else was pushed", w.read_heads(bare) == heads, w.read_heads(bare))
    rc, said = w.run_offer("wide")
    check_undelivered(w, "wide", "grant wider than declared", said, rc, "no other branch")
    w.check("and an offer pushes nothing either", w.read_heads(bare) == heads, w.read_heads(bare))
    w.git(bare, "config", "receive.denyDeletes", "true")
    rc, said = w.run_command("probe", "wide")
    left = [h for h in w.read_heads(bare) if h.startswith(PROBE_PREFIX)]
    w.check("a probe that cannot be removed is named, recorded and raised", rc == 1 and len(left) == 1 and left[0] in said and left[0] in w.read_record("wide")["order"]
            and len([i for i in w.read_items() if i.endswith(f"--key wide {FX_TAG}")]) == 2, (rc, said, left))
    w.write_adopter("scoped")
    rc, said = w.run_command("probe", "scoped")
    w.check("a scoped grant passes", rc == 0 and "the grant refuses" in said, (rc, said))
    rc, said = w.run_command("probe", "scoped", spawn=lambda argv, _act: (128, "", "") if "push" in argv else None)
    w.check("a push the remote never answered proves no scope", rc == 1 and "unproved" in said, (rc, said))


def check_fill_case(w):
    """DEPL-dShippedRelease-76 AC2, the canary of the two environments: git is asked for the adopter's password under each, the operator's own
    helper configured every time. It answers a plain git and neither of them; the grant answers the clone, and the update nothing."""
    row, scratch = {"key": "fx", "remote": FX_ADDRESS}, w.top / "fill"
    with w.set_operator():
        w.check("LIVENESS: the operator's own helper answers a plain git", w.run_fill(os.environ) == [FX_TOKEN], w.run_fill(os.environ))
        grant, plain = derive_offer_git_env(w.root, row, scratch), derive_update_env(scratch)
        helper = next(v for v in grant.values() if "adopter-fx" in v)
        at = plain["GIT_CONFIG_COUNT"]
        shared = {**plain, "GIT_CONFIG_COUNT": str(int(at) + 1), f"GIT_CONFIG_KEY_{at}": "credential.helper", f"GIT_CONFIG_VALUE_{at}": helper}
        said = {}
        for what, env, want in (("the clone has the grant's and no other", grant, [FX_SECRET]), ("the update has none", plain, []),
                                ("LIVENESS: with the grant's helper added to it the update has it", shared, [FX_SECRET])):
            got = w.run_fill(env)
            w.check(what, got == want, f"{len(got)} answered")   # never the password a break let through
            with mock.patch.dict(os.environ, env, clear=True):
                try:
                    said[what] = govkit.check_offer_env()
                except govkit.Refusal as exc:
                    said[what] = "a credential.helper that is empty" in str(exc)
    w.check("and the mode's own look at its environment passes the update's alone", list(said.values()) == [True, None, True], said)


def check_secret_case(w):
    """AC6 and AC12, and AC1 of DEPL-dShippedRelease-76: an https remote. git gets the grant's secret from the helper alone, and only where it
    asks the remote. The operator's own helper and variables reach no spawn, and the value is in no file, no command line, no environment
    and no word, a failed push's own error included. No process the update starts gets it from git."""
    bare, got = w.write_adopter("fx", remote=FX_ADDRESS), []

    def run_as_git(argv, act):
        """What git does at an https remote: it asks for the credential first, and here the bare repository then answers. The last push is
        refused with an error that spells the value, the way a remote's own text may."""
        if FX_ADDRESS not in argv:
            return None
        got.append(w.run_fill(w.spawned[-1][1]) == [FX_SECRET])
        status, out, err = act()
        return status, out, err + f"fatal: could not read https://x-access-token:{FX_SECRET}@adopter.invalid/"
    w.spawned, w.leaks = [], []
    seen = functools.partial(run_update_offer, engine="engine_seen.py")
    with w.set_operator() as home, mock.patch.object(sys.modules[__name__], "run_update_offer", seen):
        w.remove_fired()
        w.run_fill(os.environ)
        w.check("LIVENESS: the operator's own helper answers a plain git", "ambient" in w.read_fired(), w.read_fired())
        rc, said = w.run_offer("fx", spawn=run_as_git)
        w.check("the operator's helper never ran", "ambient" not in w.read_fired(), w.read_fired())
        w.check("the offer is made, and git had the secret at each call of the remote", rc == 0 and "· update ·" in said and len(got) >= 4 and all(got), (rc, got, said))
        children = json.loads((w.top / "children.json").read_text(encoding="utf-8")) if (w.top / "children.json").is_file() else []
        rc, again = w.run_offer("fx", spawn=run_as_git)
        w.check("and so had it where the offer is already there", rc == 0 and "already offered" in again and all(got), (rc, got, again))
        w.git(bare, "update-ref", "-d", HEADS + FX_BRANCH)
        w.write_rule(bare, 1)
        rc, more = w.run_offer("fx", spawn=run_as_git)
    w.check("a refused push is told without what the remote said", rc == 1 and "refused the branch" in more, (rc, more))
    mine = [(argv, env) for argv, env in w.spawned if argv[0] == "git" or "--offer" in argv]
    w.check("no git call and no update holds the token, or the operator's home", mine and not [a for a, env in mine if FX_TOKEN in env.values() or str(home) in env.values()],
            len(mine))
    asks, held = ([" ".join(argv[:4]) for argv, env in w.spawned if one(argv, env)] for one in (
        lambda argv, _env: FX_ADDRESS in argv or argv[:2] == ["git", "credential"], lambda _argv, env: "adopter-fx" in repr(env)))
    w.check("the grant's helper is in the environment of each call that asks the remote, and of no other", held == asks and {a.split()[-1] for a in asks} == {
        "fill", "ls-remote", "fetch", "push", "clone"}, [a for a in held if a not in asks] or asks)
    check_children(w, children)
    kept = w.git(bare, "log", "--all", "-p", "--format=%B") + repr(w.read_record("fx"))
    w.check("the value is in no command line, environment, file, commit, record or word",
            FX_SECRET not in repr(w.spawned) + repr(children) + said + again + more + kept and not w.leaks, w.leaks)


def check_children(w, children):
    """Each process one update started, itself among them, by its own log: none has the grant's helper, and git under the settings of each
    answers no grant. A child that drops every `GIT_*` name reads this node's own system configuration again, so it is asked as well."""
    kinds = {}
    for argv, env in children:
        kinds.setdefault(json.dumps({k: v for k, v in sorted(env.items()) if k.startswith("GIT_") or k in ("HOME", "USERPROFILE", "PATH")}), (argv, env))
    bare = [argv for argv, env in children if "GIT_CONFIG_COUNT" not in env]
    w.check("LIVENESS: the update's children are seen, those that drop git's variables among them", len(children) > len(bare) > 0, (len(children), len(bare)))
    w.check("no process the update starts has a helper of the grant's", not [argv for argv, env in children if "adopter-fx" in repr(env)])
    w.check(f"and git answers the grant to none of them, over the {len(kinds)} settings they have", not [argv for argv, env in kinds.values() if FX_SECRET in w.run_fill(env)])


def check_no_secret_case(w):
    """AC9 its second: the reference resolves to nothing, so nothing is asked of the remote."""
    store, address = w.top / "store-none.py", "https://adopter.invalid/other.git"
    store.write_text(adopter_reading.FX_STORE % (KIT.as_posix(), FX_SECRET), encoding="utf-8", newline="\n")
    w.write_adopter("none", remote=address)
    w.spawned = []
    with mock.patch.object(adopter_reading, "HELPER", store):
        rc, said = w.run_offer("none")
    check_undelivered(w, "none", "no secret resolves", said, rc, "stores the adopter's token")
    w.check("no git call names the remote", w.spawned and not [a for a, _env in w.spawned if address in a], len(w.spawned))


def check_table_case(w):
    """The table of the disposition, a refused key, a refused release, and a remote that is gone."""
    rows = [(None, "undeliverable"), ((2, []), "undeliverable"), ((1, []), "order"), ((0, ["a"]), "order"), ((0, []), "update"),
            ((3, []), "update"), ((3, ["a"]), "order"), ((3, [], ["f"]), "order"), ((4, []), "undeliverable"),
            ((0, [], [], "old"), "order"), ((3, [], [], "old"), "order"), ((2, [], [], "old"), "undeliverable")]
    got = [derive_offer_disposition(r and {"exit": r[0], "steps": {"attended": r[1]}, "findings": (*r, [])[2] if len(r) > 2 else [],
                                           "gov_commit": r[3] if len(r) > 3 else "new"}, "new") for r, _want in rows]
    w.check("each end of an update has its disposition", got == [want for _r, want in rows], got)
    made = {"release": FX_TAG, "disposition": "update", "findings": [], "lost": [], "files": [f"{OUTBOX}/gate-legs.md", f"{OUTBOX}/x/base"],
            "unrun": {"wiring": [{"subject": "a.json", "argv": ["python", "m.py", "s.json", "--unwire", "--fragment", "a.json"]}], "check": [{"subject": "demo", "argv": []}]},
            "orders": [{"id": "r", "path": f"{OUTBOX}/retrust.md", "argv": ["codex", "/hooks"]}], "hooks": [], "notes": [],
            "composition": [], "unread": "its kinds do not read"}
    text = write_offer_order(made, w.top).read_text(encoding="utf-8")
    w.check("an order names a hook to take out, a kit with no command, a row the receipt gained and the update's own note", all(ln in text.splitlines() for ln in (
        "- `a.json`: `python m.py s.json --unwire --fragment a.json`", "- `demo`", f"- `{OUTBOX}/retrust.md`: `codex /hooks`", f"- `{OUTBOX}/gate-legs.md`"))
        and "x/base" not in text, text)
    w.check("DEPL-dShippedRelease-78 S60: and that the report of the adopter's rows did not read", "What became of the rows of your overlay is not known: "
            "its kinds do not read. Your own render says it." in text.splitlines(), text)
    w.write_adopter("gone").rename(w.top / "away.git")
    w.spawned = []
    for key, tag, want in (("nobody", FX_TAG, f"{SAY} — refused · the register holds no adopter 'nobody' with a remote"),
                           ("gone", "main", f"{SAY} — refused · 'main' is no release tag"),
                           ("gone", "gov/v2020-01-01.1", f"'refs/tags/gov/v2020-01-01.1' names no commit in {w.root.as_posix()}")):
        rc, said = w.run_command("run", key, "--release", tag)
        w.check(f"{key} at {tag} is refused in its whole words, and no process is started", (rc, said.strip()) == (2, want) and not w.spawned, (rc, said))
    for word, want in (("init", "no scratch repository could be made"), ("mktree", "no probe commit could be made, git exited 128")):
        w.write_adopter(f"no-{word}")
        rc, said = w.run_offer(f"no-{word}", spawn=lambda argv, _act, word=word: (128, "", "") if word in argv else None)
        w.check(f"a git that fails at {word} is refused by name", (rc, said.strip()) == (2, f"{SAY} — refused · {want}"), (rc, said))
    for failing, want in (("reset", "the clone could not be put back to the adopter's tip"), ("add", "the offer was not staged, git exited 128"),
                          ("commit", "the offer was not committed, git exited 128")):
        with mock.patch.object(sys.modules[__name__], "run_offer_git", lambda _env, _repo, *args, failing=failing: (128 if failing in args else 0, "")):
            try:
                write_offer_branch({}, w.top, FX_TAG, {}, {}, "order", {})
                got = "no refusal"
            except govkit.Refusal as exc:
                got = str(exc)
        w.check(f"and so is one that fails at {failing}", got == f"{SAY} — refused · {want}", got)
    rc, said = w.run_offer("gone")
    check_undelivered(w, "gone", "the remote did not answer", said, rc, "check that the remote answers")


#: Each break of `REPORT_PROGRAM` its census has to find: the text taken out of the program, what stands in its place, and the finding.
REPORT_BREAKS = {
    "census-report-unpinned": ("index.load_extractors = load_own\n", "", "tag_index.load_extractors reads pinned, and the program does not replace it"),
    "census-report-import": ("import pathlib, sys\n", "import pathlib, sys, fx_planted\n",
                             "program.(module) imports fx_planted, which is no module of gov's"),
    "census-report-site": ("try:\n", "import importlib.util\ndef load_planted(path):\n    importlib.util.spec_from_file_location('x', path)\n"
                           "load_planted(sys.argv[2])\ntry:\n", "program.load_planted loads code or starts a process and has no REPORT_SITES row"),
}


def check_census_case(plant=""):
    """AC5: the census of the shipped engine and of the report's program, or of a copy with a spawn added, a reached site called
    unreachable, a guard whose answer decides nothing any more, or one of `REPORT_BREAKS`."""
    engine = (KIT / "govkit.py").read_text(encoding="utf-8")
    if plant == "census-new-spawn":
        engine = engine.replace("def cmd_plan(", "def run_planted(target):\n    subprocess.run([target])\n\n\ndef cmd_plan(", 1)
    if plant == "census-reachable":
        engine = engine.replace('"run_kit_check": "refuse"', '"run_kit_check": "unreachable"', 1)
    if plant == "census-unguarded":
        ask = "    if test_offer_mode():\n"
        at = engine.index(ask, engine.index("def print_guard_state("))
        engine = engine[:at] + ask + "        pass\n    if False:\n" + engine[at + len(ask):]
    out, put, _finding = REPORT_BREAKS.get(plant, ("", "", ""))
    return print_census(engine, (KIT / "upgrade_steps.py").read_text(encoding="utf-8"), REPORT_PROGRAM.replace(out, put, 1))


#: Each case by its name, which `--selftest` runs in this order.
CASES = {
    "canary": check_canary_case, "canaries-off": check_off_case, "plain-env": check_env_case,
    "local-filter": functools.partial(check_config_case, key="filter.x.clean"),
    "local-fsmonitor": functools.partial(check_config_case, key="core.fsmonitor"),
    "root-program": check_root_program_case, "pushed": check_pushed_case, "push-cut": check_cut_case,
    "step-attended": functools.partial(check_order_case, key="heavy", stopped="heavy/by-hand", fired={"stepup", "stepwitness"}, install="heavy"),
    "steps-attended-policy": functools.partial(check_order_case, key="policy", stopped="demo/move",
                                               files={".governance/policy.toml": '[install]\nsteps = "attended"\n'}),
    "conflict": check_conflict_case, "lost-leg": check_lost_case, "unattributed": check_unattributed_case, "lost-orphaned": check_orphaned_case, "readers": check_reader_case, "link-out": check_link_case, "push-refused": check_refused_case, "grant-wide": check_wide_case, "secret-path": check_secret_case,
    "canary-fill": check_fill_case, "no-secret": check_no_secret_case, "table": check_table_case,
    "hooks-unrun": functools.partial(check_hooks_case, key="hooks", install="plain", word="update", hooks=("seed", "adopt"), lines=()),
    "no-memory-tree": functools.partial(check_hooks_case, key="lacks", install="heavy", word="order", hooks=("adopt",),
                                        lines=(f"No command is given for `test.seed`: your install does not claim the kit `{FX_HOOK_KITS[0]}`.",)),
    "order-shape": check_shape_case, "orders-graded": functools.partial(check_graded_case, plant="orders-graded"),
    "orders-malformed": functools.partial(check_graded_case, plant="orders-malformed"),
}
#: And the names under which one half of a case is asked for alone.
PLANTS = {**CASES, **{f"canary-{k}": functools.partial(check_canary_case, kinds=(k,)) for k in CANARY_KINDS},
          **{f"reader-{half}": functools.partial(check_reader_case, halves=(half,)) for half in ("beside", "path", "shadow", "own")},
          "local-hooks": functools.partial(check_canary_case, kinds=("git-hook",)), "ambient": check_secret_case, "two-envs": check_secret_case,
          **dict.fromkeys(("step-isolated", "rendered-kit", "grant-scoped"), check_pushed_case)}
CENSUS = ("census", "census-new-spawn", "census-reachable", "census-unguarded", *REPORT_BREAKS)


def run_offer_cases(names, stub="") -> int:
    """The cases `names` over one world of their own -> 0 where every check held, else 1; each case's closing line says how long it took."""
    env = {k: v for k, v in kit_release.read_clean_env().items() if (not k.startswith("GOV") or k in ("GOV_BASH", "GOV_PYTHON"))
           and k.lower() != "nodefaultcurrentdirectoryinexepath"}
    env |= {"CLAUDE_CODE_SESSION_ID": "s-fx", "GOV_RUNLOG": "0", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull}
    began, top, missed = time.monotonic(), tempfile.mkdtemp(prefix="of-"), 0
    try:
        with mock.patch.dict(os.environ, env, clear=True):
            w = OfferWorld(top)
            w.stub, missed = stub, len(w.misses)
            print(f"offer: the world · {missed} missed · {time.monotonic() - began:.0f} s")
            for name in names if not missed else ():
                began, w.misses = time.monotonic(), []
                print(f"offer: case {name}")
                PLANTS[name](w)
                w.check("no line holds the planted secret", FX_SECRET not in w.said, w.said)
                print(f"offer: case {name} · {len(w.misses)} missed · {time.monotonic() - began:.0f} s")
                missed += len(w.misses)
    finally:
        govkit.upgrade_steps.remove_tree(top)
    return 1 if missed else 0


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


def main(argv) -> int:
    ap = argparse.ArgumentParser(prog="offer.py", description=__doc__.split("\n\n")[0], allow_abbrev=False)
    ap.add_argument("--fixture", action="store_true", help="with --plant, one planted case")
    ap.add_argument("--plant", choices=(*PLANTS, *CENSUS))
    ap.add_argument("--stub", choices=("mode-off", "run-hooks"),
                    help="take the mode out of the update a canary case runs, or run in the clone what an update owes")
    ap.add_argument("--selftest", action="store_true", help="every case, over one world of their own")
    sub = ap.add_subparsers(dest="verb")
    run = sub.add_parser("run", help="make the offer of one release to one adopter")
    run.add_argument("--release", required=True, help="the release tag")
    for verb in (run, sub.add_parser("probe", help="whether the adopter's grant reaches the offer's branches alone")):
        verb.add_argument("key", help="the adopter's key in the register")
    a = ap.parse_args(argv)
    if [a.verb is not None, a.selftest, a.fixture].count(True) != 1 or a.fixture != bool(a.plant) or (a.stub and not a.fixture):
        ap.error("give run or probe, or --selftest, or --fixture with --plant <case>")
    if a.plant in CENSUS:
        return check_census_case(a.plant)
    if a.fixture:
        return run_offer_cases([a.plant], a.stub or "")
    if a.selftest:
        check_suite_grant(os.path.basename(sys.argv[0]), "the offer selftest leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
        return max(check_census_case(), run_offer_cases(CASES))
    try:
        root = govkit.repo_root()
        if a.verb == "probe":
            return run_probe(root, a.key)
        got = run_offer(root, a.key, a.release)
    except govkit.Refusal as exc:
        print(exc)
        return 2
    print(f"{SAY} — {a.key} · {a.release} · {got['disposition']} · " + (got["why"] or (
        "already offered" if got["before"] else f"on {OFFER_PREFIX}{a.release.rpartition('/')[2]}"))
        + (f" · {got['lost']} change(s) of the adopter's gone, which its order names" if got.get("lost") else ""))
    return 1 if got["disposition"] == "undeliverable" else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.modules["offer"] = sys.modules["__main__"]
    sys.exit(main(sys.argv[1:]))
