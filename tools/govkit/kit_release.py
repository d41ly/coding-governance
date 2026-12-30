#!/usr/bin/env python3
"""kit_release.py — `kits.cut`: the annotated release tag of the kits and the notes generated since the tag before it
(DEPL-dShippedRelease-3). `govkit.py cut` is its command; `shims.py` reads the releases through it.

    python <this kit>/govkit.py cut [--tip <sha>]                      cut a release at the default branch's tip, or at <sha>
    python <this kit>/govkit.py cut --tick                             cut what `kits.cadence` says is due now
    python <this kit>/govkit.py cut --check <file> --prev <rev> --head <rev>
                                                                       one `MISSING` line per landing or version the notes omit
    python <this kit>/govkit.py cut --notes <tag>                      a tag's notes, then its span's landings read again
    python <this kit>/kit_release.py --fixture --case <case> | --all   the planted cases, each in a scratch world of its own

THE TAG is `gov/v<UTC date>.<n>`, annotated, on the default branch's first-parent line. `read_release_tags` is its one
reader: a lightweight tag, a tag of another object, one whose date is no date and one off that line are each skipped with
one line on stderr, and a tag of another name is never read. A tag is public: it is never moved and never removed.

THE NOTES are generated from the landing records on that line since the tag before, each read by the loop kit's
`deploy_items.py read-landing`, and from each kit's version at the two ends. With no tag yet they start at the first parent
of the oldest landing record, since no commit before it says anything of a landing. `check_release_notes` is run over
them before the tag is made. A record whose claim is refused is left out, with a line, because any push grant can write one;
a read that did not answer refuses the cut, and is never an empty span.

THE CUT reads the tip, the landing records and the tags in one `ls-remote`, so what it decides on is the remote's own
answer and never this clone's. Where the tag it pushes exists by then, another cut took the number: it reads again, takes the
next one and writes its notes since that one, up to `flow.route-backs` times. Any other refusal, or one time more, raises
the owner item `kits-cut`, and leaves no tag here.

GOV FIRST (DEPL-dShippedRelease-18). A commit is cut only where its own tree says that gov took every upgrade step declared
there, as `upgrade_steps.py#read_gov_first` reads it: no adopter is handed a release gov did not survive. Any other answer
makes no notes and no tag, and raises the item, whose recommendation is `decline`, since what a commit's tree says never changes.

THE PLATFORMS (DEPL-dShippedRelease-26). Then the run-gates kit's `platform_matrix.py verify` says what is known of each platform
`platforms.supported` names at that commit, and its lines close the notes as a `platforms` section, so a release says what was
verified. They are appended and not generated, since a record of a held run is this node's and the notes are every node's. Where it
exits 1, under `platforms.verify` at `bar` or `ci`, nothing is tagged. The item is raised where a platform reads `red`, and its
recommendation is `decline`; one that is only unverified raises none, since a CI job may still be running and the next tick asks again.

THE CADENCE. `daily` and `weekly` cut once where no tag is dated in the period; `every-landing` makes one tag per landing,
oldest first, each on its own commit; `owner-cut` raises one item for the newest landing, at most once in a
`kits.watch-cadence` period, and cuts at that commit once it reads `cut`. A period with no landing cuts nothing. An item of the
commit that reads `decline` stops every value, and one still open holds it. The witness is the tag or the item, both on the
remote, so a second node needs no lease here.

Exit 0 cut, or nothing to cut; 1 a `MISSING` line, a push refused, no green gov-first record or a platform not verified; 2 refused: nothing was decided.

WHAT IT DOES NOT CHECK: a landing that left no record, which nothing here sees; that a line of the notes beyond the span is
true, since `--check` asks what is missing alone and the role `gov-deployer` judges the rest; a landing's units and outcome,
which are the record's claim; and the node's clock, whose UTC date the tag takes.
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import datetime
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
from unittest import mock

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import govkit  # noqa: E402  the deployer beside this file: its remote ladder, its policy reader and its version readers

# The bounded read of what a remote advertises and the grammar of a release tag (DEPL-dShippedRelease-7 S1), INLINED
# byte-identically from the canonical copy named on its marker line; the runner it calls is the engine's own copy.
run_bounded = govkit.run_bounded
# >>> remote_probe_py -- canonical copy: remote_probe.py in the gov lib dir (byte-identical; gated)
#: A release tag of the kits, `gov/v<ISO date>.<number>`, the date in UTC.
RELEASE_TAG_RE = re.compile(r"gov/v(\d{4}-\d{2}-\d{2})\.(\d+)")


def read_remote_refs(remote, *patterns, symref=False, cwd=None, timeout=20):
    """`(rows, "")`, what `remote` advertises under `patterns` as `(sha, ref)` pairs, or `(None, why)` where it did not
    answer: a remote that holds none of them answers `[]`, so the two are never one reading. With `symref` a symbolic ref
    adds its own pair, `("ref: <the ref it names>", ref)`. One `git ls-remote` from `cwd`, at most `timeout` seconds, that
    fetches nothing and asks nobody for a credential. `why` completes a sentence whose subject is the remote and never
    spells the remote nor what git said of it, since either may hold a secret."""
    held = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY")
    env = {**{k: v for k, v in os.environ.items() if k not in held}, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    argv = ["git", "ls-remote", *(["--symref"] if symref else []), "--", str(remote), *patterns]
    try:
        status, out, _err = run_bounded(argv, None if cwd is None else str(cwd), timeout, env=env)
    except OSError as exc:
        return None, f"did not answer ({type(exc).__name__})"
    if status != 0:
        return None, f"did not answer ({f'nothing within {timeout} s' if status == 'TIMEOUT' else f'exit {status}'})"
    pairs = (ln.split("\t") for ln in out.splitlines())
    return [(p[0], p[1].strip()) for p in pairs if len(p) == 2 and re.fullmatch(r"[0-9a-f]{40,64}|ref: \S+", p[0])], ""


def derive_release_rows(rows):
    """The release tags among `read_remote_refs`' `rows` as `{tag, sha, date, n}`, `sha` the commit each tags, by date and
    then number. A lightweight tag advertises no peeled `<ref>^{}` pair and is left out, and so is one with no real date."""
    import datetime
    found = []
    for sha, ref in rows:
        hit = RELEASE_TAG_RE.fullmatch(ref.removeprefix("refs/tags/").removesuffix("^{}")) if ref.endswith("^{}") else None
        try:
            if hit and datetime.date.fromisoformat(hit[1]):
                found.append({"tag": hit[0], "sha": sha, "date": hit[1], "n": int(hit[2])})
        except ValueError:
            continue
    return sorted(found, key=lambda r: (r["date"], r["n"]))
# <<< remote_probe_py


SAY = "cut"
#: A release tag's name, the block's one grammar, and where the tags are.
TAG_RE = RELEASE_TAG_RE
TAG_REFS, TAG_GLOB = "refs/tags/", "refs/tags/gov/v*"
LANDING_REFS = "refs/gov/landing/"
#: The fields of a landing record a line of the notes states, of those `read-landing` prints.
NOTED_FIELDS = ("builds", "units", "outcome", "core")
#: The owner item of a cut: its kind, and the program slug it is posted under, which no build folder holds.
ITEM_KIND, ITEM_SLUG = "kits-cut", "kitsCut"
#: What an owner answers an item with that lets the commit be cut, and that stops it.
ITEM_GO, ITEM_STOP = ("cut", "retry"), "decline"
CADENCES = ("daily", "weekly", "every-landing", "owner-cut")
#: Seconds one git call here, one call that asks the remote, a push through the repository's hooks, and one kit verb may take.
GIT_BOUND, REMOTE_BOUND, PUSH_BOUND, VERB_BOUND = 120, 120, 900, 300


# --------------------------------------------------------------------------------------------- the readers it stands on
def read_clean_env() -> dict:
    """This environment without the variables a git hook exports, and with no prompt for a credential."""
    return {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "GIT_TERMINAL_PROMPT": "0"}


def run_git(root, *args, text=None, bound=GIT_BOUND) -> tuple[int, str, str]:
    """`(exit, stdout, stderr)` of git in `root`, `text` its stdin; exit 124 where it passed `bound` seconds."""
    try:
        p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, timeout=bound, env=read_clean_env(),
                           **({"stdin": subprocess.DEVNULL} if text is None else {"input": text.encode("utf-8")}))
    except subprocess.TimeoutExpired:
        return 124, "", f"it did not answer within {bound} s"
    return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")


def run_kit_verb(root, home, anchor, *argv) -> tuple[int, str, str]:
    """`(exit, stdout, stderr)` of the sibling kit `home`'s script `anchor` run in `root`: a kit imports no sibling. A kit that
    does not resolve and a call past `VERB_BOUND` are each a Refusal, so neither reads as an answer."""
    try:
        script = pathlib.Path(govkit.resolve_kit_dir(home, anchor, KIT)) / anchor
        p = subprocess.run([sys.executable, str(script), *argv], cwd=str(root), capture_output=True, timeout=VERB_BOUND,
                           stdin=subprocess.DEVNULL, env=read_clean_env())
    except (LookupError, OSError) as exc:
        raise govkit.Refusal(f"{SAY} — refused · {exc}") from None
    except subprocess.TimeoutExpired:
        raise govkit.Refusal(f"{SAY} — refused · {anchor} {argv[0]} did not answer within {VERB_BOUND} s") from None
    return p.returncode, *(s.decode("utf-8", "replace").replace("\r", "") for s in (p.stdout, p.stderr))


def read_policy_value(key, root):
    """The value `key` has at the landed revision. A Refusal where it does not read, and where the file sets this key to a value
    its row refuses, which the policy kit answers from an older revision: a public tag is never cut on a guess."""
    try:
        value, source, reason = govkit.read_policy_value(key, root)
    except LookupError as exc:
        raise govkit.Refusal(f"{SAY} — refused · {key} is unread: {exc}") from None
    if source == "last-valid" and key in str(reason or key):
        raise govkit.Refusal(f"{SAY} — refused · {key} is set to a refused value at the landed revision: {reason}")
    return value


def read_line_tips(root) -> list[str]:
    """The refs that may name the default branch here, the remote's first, as the shim window reads them."""
    remote, branch, _observed, refusal = govkit.resolve_remote(root)
    if refusal:
        raise govkit.Refusal(f"{SAY} — refused · {refusal}")
    branch = branch or "main"
    return ([f"refs/remotes/{remote}/{branch}"] if remote else []) + [f"refs/heads/{branch}"]


def read_first_parents(root, rng) -> list[str]:
    """The commits of the first-parent line of `rng`, oldest first; a Refusal where git reads no such range."""
    rc, out, err = run_git(root, "rev-list", "--first-parent", "--reverse", *([rng] if isinstance(rng, str) else rng), "--")
    if rc != 0:
        raise govkit.Refusal(f"{SAY} — refused · the first-parent line does not read, git rev-list exited {rc}: {err.strip()[-200:]}")
    return out.split()


def read_release_tags(root) -> list[dict]:
    """S1: each release tag of this clone as `{tag, sha, date, n}`, ordered by date and number. A tag of `TAG_RE`'s grammar that is
    lightweight, tags no commit, carries no real date or sits off the default branch's first-parent line is skipped with a line on
    stderr; where no tag has that grammar the answer is empty, and no branch is resolved."""
    rc, out, err = run_git(root, "for-each-ref", "--format=%(refname)%09%(objecttype)%09%(*objecttype)%09%(*objectname)", TAG_GLOB)
    if rc != 0:
        raise govkit.Refusal(f"{SAY} — refused · the tags do not read, git for-each-ref exited {rc}: {err.strip()[-200:]}")
    found = []
    for line in out.splitlines():
        ref, kind, target, sha = line.split("\t")
        hit = TAG_RE.fullmatch(ref.removeprefix(TAG_REFS))
        if hit:
            found.append((hit, kind, target, sha))
    if not found:
        return []
    tip = next((t for t in read_line_tips(root) if run_git(root, "rev-parse", "--verify", "-q", t + "^{commit}")[0] == 0), None)
    if tip is None:
        raise govkit.Refusal(f"{SAY} — refused · this clone holds release tags and no default branch to read them against")
    line, rows = set(read_first_parents(root, tip)), []
    for hit, kind, target, sha in found:
        why = ""
        try:
            datetime.date.fromisoformat(hit[1])
        except ValueError:
            why = f"{hit[1]} is no date"
        if kind != "tag":
            why = "a lightweight tag holds no notes"
        elif target != "commit":
            why = f"it tags a {target or 'tag'}, not a commit"
        elif not why and sha not in line:
            why = f"{sha[:8]} is not on the first-parent line of {tip}"
        if why:
            print(f"{SAY} — tag skipped · {hit[0]} · {why}", file=sys.stderr)
        else:
            rows.append({"tag": hit[0], "sha": sha, "date": hit[1], "n": int(hit[2])})
    return sorted(rows, key=lambda r: (r["date"], r["n"]))


def read_remote_state(root) -> dict:
    """`{remote, branch, tip, landed, tags}`: the default branch's advertised tip, the shas a landing record is kept for and each
    release tag's object, from one `ls-remote`; then the branch and the tags fetched, so what is read after it is here. A Refusal
    where the remote does not answer: that is a dead probe, and never an empty span."""
    remote, branch, _observed, refusal = govkit.resolve_remote(root)
    if refusal or not remote:
        raise govkit.Refusal(f"{SAY} — refused · {refusal or 'this clone has no remote to cut a release on'}")
    asked = [f"refs/heads/{branch}"] if branch else []
    rows, why = read_remote_refs(remote, "HEAD", *asked, LANDING_REFS + "*", TAG_GLOB, symref=True, cwd=root, timeout=REMOTE_BOUND)
    if rows is None:
        raise govkit.Refusal(f"{SAY} — refused · dead probe · the remote {why}")
    held, head = {}, ""
    for value, ref in rows:
        if value.startswith("ref: refs/heads/") and ref == "HEAD":
            head = value.removeprefix("ref: refs/heads/")
        else:
            held[ref] = value
    branch = branch or head
    tip = held.get(f"refs/heads/{branch}") or (held.get("HEAD") if branch == head else None)
    if not branch or not tip:
        raise govkit.Refusal(f"{SAY} — refused · dead probe · the remote advertises no default branch")
    rc, _out, err = run_git(root, "fetch", "--quiet", "--no-tags", remote, f"+refs/heads/{branch}:refs/remotes/{remote}/{branch}",
                            f"+{TAG_GLOB}:{TAG_GLOB}", bound=REMOTE_BOUND)
    if rc != 0:
        raise govkit.Refusal(f"{SAY} — refused · dead probe · the default branch was not fetched, git fetch exited {rc}: "
                             f"{err.strip()[-200:]}")
    return {"remote": remote, "branch": branch, "tip": tip,
            "landed": {r.removeprefix(LANDING_REFS) for r in held if r.startswith(LANDING_REFS)},
            "tags": {r.removeprefix(TAG_REFS): v for r, v in held.items() if r.startswith(TAG_REFS) and not r.endswith("^{}")}}


def read_published_tags(root, state) -> list[dict]:
    """`read_release_tags`' rows whose tag the remote advertised: a tag a cut that died left here alone is no release."""
    return [r for r in read_release_tags(root) if r["tag"] in state["tags"]]


# --------------------------------------------------------------------------------------------- the span and the notes
def read_landing_record(root, sha) -> dict | None:
    """The fields of the landing record of the full `sha`, or None, a line printed, where its claim is refused. The reader is the
    loop kit's `read-landing`; its exit 1 is an answer only beside the line it prints with it, since a reader that crashed exits
    1 as well. Every other answer is a dead probe, and a Refusal."""
    rc, out, err = run_kit_verb(root, "loop", "deploy_items.py", "read-landing", sha)
    said = (out.strip() or err.strip() or "it printed nothing").splitlines()[-1]
    if rc == 0:
        fields = dict(ln.split("\t", 1) for ln in out.splitlines() if "\t" in ln)
        if fields.get("sha") == sha and all(fields.get(k) for k in NOTED_FIELDS):
            return fields
    elif rc == 1 and re.match(rf"landing — {sha[:8]} · (?:absent|refused)\b", said):
        print(f"{SAY} — landing left out · {said}", file=sys.stderr)
        return None
    raise govkit.Refusal(f"{SAY} — refused · dead probe · read-landing {sha[:8]} exited {rc}: {said[:200]}")


def derive_cut_span(root, prev, head, state=None) -> dict:
    """S2: `{base, head, prev-tag, first, landings}` of the first-parent line `<prev>..<head>`, `landings` the record of each commit
    on it that has one, oldest first. With `prev` None the base is the first parent of the oldest commit a record of the line stands
    for (F1), and `""` where there is none. `state` is what `read_remote_state` answered where the caller just read it."""
    state = read_remote_state(root) if state is None else state
    line = read_first_parents(root, [head, f"^{prev}"] if prev else head)
    landings = [got for got in (read_landing_record(root, sha) for sha in line if sha in state["landed"]) if got]
    base, first = prev or "", not prev
    if first and landings:
        rc, out, _err = run_git(root, "rev-parse", "--verify", "-q", landings[0]["sha"] + "^1")
        if rc != 0:
            raise govkit.Refusal(f"{SAY} — refused · the oldest landing record is on {landings[0]['sha'][:8]}, which has no parent to "
                                 "start the first release at")
        base = out.strip()
    tag = next((r["tag"] for r in reversed(read_release_tags(root)) if r["sha"] == prev), "") if prev else ""
    return {"base": base, "head": head, "prev-tag": tag, "first": first, "landings": landings}


def render_landing_line(got) -> str:
    """The notes' one line for the landing record `got`."""
    return f"- {got['sha'][:8]} · {got['builds']} · {got['units']} · {got['outcome']} · core {got['core']}"


def derive_kit_deltas(base, head, root) -> list[tuple[str, str, str]]:
    """`[(kit, its version at base, at head)]` of each kit whose version value differs, by id. The kits and their descriptors are
    read at each commit, never in this worktree, so two nodes read the same; a kit one end lacks is read there by the other
    end's descriptor, and prints the reader's own `(…)` word instead of a number nobody wrote."""
    root, batch, ends = pathlib.Path(root), govkit.upgrade_steps.build_blob_batch(root), []
    try:
        for commit in (base, head):
            reg, why = govkit.read_registry_at(root, commit)
            if reg is None:
                raise govkit.Refusal(f"{SAY} — refused · the kits at {commit[:8]} do not read: {why}")
            troot = govkit.derive_tool_root(root)
            ends.append({e["id"]: govkit.read_descriptor_at(root, commit, govkit.resolve_prefix_token(e["descriptor"], troot), batch=batch)
                         for e in reg.get("entry") or [] if e.get("id") and e.get("descriptor")})
        found = []
        for kit in sorted({*ends[0], *ends[1]}):
            descs = [end.get(kit) for end in ends]
            old, new = (govkit.derive_version_value(d, govkit.resolve_entry_version_at(root, d, commit, batch=batch))
                        if (d := own or next((x for x in descs if x), None)) else "(unresolvable)"
                        for own, commit in zip(descs, (base, head)))
            if old != new:
                found.append((kit, old, new))
        return found
    finally:
        batch.remove_process()


def derive_release_notes(prev, head, root, tag="", span=None) -> str:
    """S3: the notes of the span `<prev>..<head>`, opening on `tag` where one is given: a function of the span's records and the
    two commits alone, so two runs give the same bytes. `span` is `derive_cut_span`'s where the caller read it."""
    span = derive_cut_span(root, prev, head) if span is None else span
    base, tip = span["base"][:8], span["head"][:8]
    since = (f"first release, baseline {base}" if span["first"] else
             f"since {span['prev-tag']} at {base}" if span["prev-tag"] else f"since {base}")
    kits = derive_kit_deltas(span["base"], span["head"], root)
    lines = [*([tag, ""] if tag else []), f"{since}, through {tip}", "", f"landings ({len(span['landings'])})",
             *(render_landing_line(got) for got in span["landings"]), "", f"kit versions ({len(kits)})",
             *(f"- {kit} {old} -> {new}" for kit, old, new in kits)]
    return "\n".join(lines) + "\n"


def read_platform_lines(root, sha) -> tuple[int, list[str]]:
    """`(exit, lines)` of the run-gates kit's reading of each supported platform at `sha`, each line `<platform> · <state> · <how>`. Its
    exit 1 is an answer only beside those lines, as `read_landing_record`'s is; anything else is a Refusal."""
    rc, out, err = run_kit_verb(root, "run-gates", "platform_matrix.py", "verify", "--sha", sha)
    head = "platform — "
    lines = [ln.removeprefix(head) for ln in out.splitlines() if ln.startswith(head)]
    if rc not in (0, 1) or not lines:
        raise govkit.Refusal(f"{SAY} — refused · the platforms at {sha[:8]} do not read, exit {rc}: "
                             f"{(err.strip() or out.strip() or 'nothing said').splitlines()[-1][:300]}")
    return rc, lines


def render_platform_section(lines) -> str:
    """The section of the notes that says what was known of each platform when the release was cut."""
    return "\n".join(["", f"platforms ({len(lines)})", *(f"- {ln}" for ln in lines)]) + "\n"


def check_release_notes(notes, prev, head, root, span=None) -> list[str]:
    """S4: what the notes omit of the span: each landing whose `<sha8>` opens no line of theirs, then each kit whose version
    line they lack. A line is read whole, so a sha or a version inside another line is no mention of it."""
    span = derive_cut_span(root, prev, head) if span is None else span
    lines = {ln.rstrip() for ln in notes.splitlines()}
    named = {m[1] for m in (re.match(r"- ([0-9a-f]{8}) · ", ln) for ln in lines) if m}
    kits = [f"{kit} {old} -> {new}" for kit, old, new in derive_kit_deltas(span["base"], span["head"], root)] if span["base"] else []
    return [got["sha"][:8] for got in span["landings"] if got["sha"][:8] not in named] + [k for k in kits if f"- {k}" not in lines]


# --------------------------------------------------------------------------------------------- the owner items
def read_cut_items(root) -> dict:
    """`{key: (the UTC date it was raised, the option it was answered, or None while it is open)}` of every `kits-cut` item, by the
    runtime kit's reader. A Refusal where the mailbox does not read: a decline nobody read would be cut over."""
    rc, out, err = run_kit_verb(root, "runtime", "owner_items.py", "read", ITEM_KIND, ITEM_SLUG)
    rows = [ln.split("\t") for ln in out.splitlines() if ln.count("\t") == 3]
    if rc != 0:
        raise govkit.Refusal(f"{SAY} — refused · the owner items do not read, exit {rc}: {(out.strip() or err.strip())[-200:]}")
    return {key: (utc[:10], None if option == "-" else option) for _id, key, utc, option in rows}


def write_cut_item(root, options, recommended, sha) -> int:
    """One `kits-cut` item for the commit `sha`, its lines printed -> 0, or 1 where it was not raised."""
    rc, out, err = run_kit_verb(root, "runtime", "owner_items.py", "raise", ITEM_KIND, ITEM_SLUG, "--option", *options,
                                "--recommend", recommended, "--key", sha[:12])
    print((out.strip() or err.strip() or "it printed nothing") if rc == 0 else
          f"{SAY} — the owner item of {sha[:8]} was not raised, exit {rc}: {(out.strip() or err.strip() or 'nothing said').splitlines()[-1][:300]}")
    return 0 if rc == 0 else 1


# --------------------------------------------------------------------------------------------- the cut
def derive_next_tag(date, names) -> str:
    """The next free release tag of the ISO `date` past those of `names`, every tag the remote advertises."""
    held = [int(m[2]) for m in map(TAG_RE.fullmatch, names) if m and m[1] == date]
    return f"gov/v{date}.{max(held, default=0) + 1}"


def write_release_tag(root, state, tag, sha, notes) -> tuple[str, str]:
    """S5: the annotated `tag` on `sha` with `notes` as its message, pushed -> `("pushed", "")`; `("taken", "")` where the remote
    holds another tag of that name by now; or `("refused", why)`. What the remote holds says which, never a message git wrote, so
    a push whose answer was lost is read right too. Any end but the first leaves no tag of that name here."""
    ref = TAG_REFS + tag
    # -f: a tag of this name that the remote does not hold is one a cut that died left in this clone.
    rc, _out, err = run_git(root, "tag", "-f", "-a", "--no-sign", "--cleanup=verbatim", "-F", "-", tag, sha, text=notes)
    if rc != 0:
        return "refused", f"git tag exited {rc}: {err.strip()[-200:]}"
    mine = run_git(root, "rev-parse", ref)[1].strip()
    rc, _out, err = run_git(root, "push", "--quiet", "--", state["remote"], f"{ref}:{ref}", bound=PUSH_BOUND)
    if rc == 0:
        return "pushed", ""
    rows, _why = read_remote_refs(state["remote"], ref, cwd=root, timeout=REMOTE_BOUND)
    held = next((s for s, r in rows or [] if r == ref), "")
    if held and held == mine:
        return "pushed", ""
    run_git(root, "update-ref", "-d", ref)
    if held:
        return "taken", ""
    said = next((ln.strip() for ln in err.splitlines() if re.match(r"\s*(?:remote:|!)", ln)), "")
    return "refused", f"git push exited {rc}" + (f": {said[:200]}" if said else "") + (
        "" if rows is not None else ", and the remote did not say whether it holds the tag")


def resolve_cut_tip(root, tip, state) -> str:
    """The commit a cut tags: the advertised tip, or the commit `tip` names, a Refusal where the default branch's first-parent line
    does not hold it."""
    if tip is None:
        return state["tip"]
    rc, out, _err = run_git(root, "rev-parse", "--verify", "-q", tip + "^{commit}")
    if rc != 0 or out.strip() not in read_first_parents(root, state["tip"]):
        raise govkit.Refusal(f"{SAY} — refused · --tip {tip} is no commit of the default branch's first-parent line")
    return out.strip()


def run_cut(root, tip=None, now=None) -> int:
    """S5: one release cut at `tip`, or at the advertised tip -> the exit. See the module docstring."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    bound, head, tag = int(read_policy_value("flow.route-backs", root)), None, ""
    for _attempt in range(bound + 1):
        state = read_remote_state(root)
        head = head or resolve_cut_tip(root, tip, state)
        rows = read_published_tags(root, state)
        prev = rows[-1] if rows else None
        span = derive_cut_span(root, prev and prev["sha"], head, state)
        if not span["landings"]:
            print(f"{SAY} — nothing landed" + (f" since {prev['tag']}" if prev else ""))
            return 0
        record, why = govkit.upgrade_steps.read_gov_first(root, head)
        if record != "green":
            print(f"{SAY} refused — {head[:8]} has no green gov-first record: {why}")
            write_cut_item(root, ("retry", ITEM_STOP), ITEM_STOP, head)
            return 1
        failed, platforms = read_platform_lines(root, head)
        if failed:
            print("\n".join([f"{SAY} refused — {head[:8]} is not verified on each platform, and platforms.verify asks for it", *platforms]))
            if any(ln.split(" · ")[1] == "red" for ln in platforms):
                write_cut_item(root, ("retry", ITEM_STOP), ITEM_STOP, head)
            return 1
        tag = derive_next_tag(now.strftime("%Y-%m-%d"), state["tags"])
        notes = derive_release_notes(prev and prev["sha"], head, root, tag, span) + render_platform_section(platforms)
        missing = check_release_notes(notes, prev and prev["sha"], head, root, span)
        if missing:
            print("\n".join(f"MISSING {what}" for what in missing))
            print(f"{SAY} — refused · {tag} · its own notes miss {len(missing)}, so no tag was made")
            return 1
        ended, why = write_release_tag(root, state, tag, head, notes)
        if ended == "pushed":
            print(f"{SAY} — {tag} · {head[:8]} · {len(span['landings'])} landing(s) since "
                  + (prev["tag"] if prev else f"the baseline {span['base'][:8]}"))
            return 0
        if ended != "taken":
            break
        why = "another cut took each number it asked for"
        print(f"{SAY} — {tag} was taken by another cut")
    print(f"{SAY} — refused · {tag} · {why}")
    write_cut_item(root, ("retry", ITEM_STOP), "retry", head)
    return 1


# --------------------------------------------------------------------------------------------- the cadence
def derive_period_key(kind, date) -> str:
    """The key of the period of `kind`, `daily` or `weekly`, that the ISO `date` falls in, as the runtime kit's cadence spells it."""
    if kind == "daily":
        return date
    year, week, _day = datetime.date.fromisoformat(date).isocalendar()
    return f"{year}-W{week:02d}"


def derive_cut_due(value, watch, now, root) -> dict:
    """S6: `{cut, ask, why}` under the cadence `value`: the commits to cut at, oldest first, None among them for the advertised tip; the
    commit to raise the owner's item for, or None; and the line's words where there is neither. `watch` is `kits.watch-cadence`."""
    if value not in CADENCES:
        raise govkit.Refusal(f"{SAY} — refused · kits.cadence reads {value!r}, none of {', '.join(CADENCES)}")

    def render_none(why):
        return {"cut": [], "ask": None, "why": why}
    state, today = read_remote_state(root), now.strftime("%Y-%m-%d")
    rows = read_published_tags(root, state)
    if value in ("daily", "weekly"):
        key = derive_period_key(value, today)
        held = next((r for r in reversed(rows) if derive_period_key(value, r["date"]) == key), None)
        if held:
            return render_none(f"skipped · {value} {key} is witnessed by {held['tag']}")
    span = derive_cut_span(root, rows[-1]["sha"] if rows else None, state["tip"], state)
    landed = [got["sha"] for got in span["landings"]]
    if not landed:
        return render_none("nothing landed" + (f" since {rows[-1]['tag']}" if rows else ""))
    items = read_cut_items(root)
    if value != "owner-cut":
        due = []
        for sha in landed if value == "every-landing" else [state["tip"]]:
            raised, option = items.get(sha[:12], (None, ITEM_GO[0]))
            if option in ITEM_GO:
                due.append(sha)
            elif option != ITEM_STOP:   # an item is open: an older commit is never passed over while its owner is asked
                return {"cut": due, "ask": None, "why": f"held · the owner item of {sha[:8]} is open"}
        return {"cut": due, "ask": None, "why": "" if due else f"declined · the owner item of {sha[:8]}"}
    # The newest landing the owner said `cut` to, though a later one landed since: the answer is to that commit.
    go = next((sha for sha in reversed(landed) if items.get(sha[:12], ("", None))[1] in ITEM_GO), None)
    if go:
        return {"cut": [go], "ask": None, "why": ""}
    tip = landed[-1]
    if tip[:12] in items:
        return render_none(f"declined · the owner item of {tip[:8]}" if items[tip[:12]][1] == ITEM_STOP else
                           f"held · the owner item of {tip[:8]} is open")
    if watch in ("daily", "weekly"):
        key = derive_period_key(watch, today)
        if any(derive_period_key(watch, raised) == key for raised, _option in items.values()):
            return render_none(f"skipped · the owner was asked in {key} already")
    return {"cut": [], "ask": tip, "why": ""}


def run_cut_tick(root, now=None) -> int:
    """`cut --tick`: what `derive_cut_due` answers, done -> 0, or the exit of the first cut that failed."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    due = derive_cut_due(read_policy_value("kits.cadence", root), read_policy_value("kits.watch-cadence", root), now, root)
    if due["ask"]:
        return write_cut_item(root, ("cut", ITEM_STOP), ITEM_STOP, due["ask"])
    for sha in due["cut"]:
        rc = run_cut(root, sha, now)
        if rc != 0:
            return rc
    if due["why"]:
        print(f"{SAY} — {due['why']}")
    return 0


# --------------------------------------------------------------------------------------------- the command
def print_notes_check(root, path, prev, head) -> int:
    """`cut --check`: one `MISSING` line per thing the notes in the file `path` omit of `<prev>..<head>` -> 1, else 0."""
    try:
        notes = pathlib.Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise govkit.Refusal(f"{SAY} — refused · the notes {path} do not read: {exc}") from None
    ends = []
    for what, rev in (("--prev", prev), ("--head", head)):
        rc, out, _err = run_git(root, "rev-parse", "--verify", "-q", rev + "^{commit}")
        if rc != 0:
            raise govkit.Refusal(f"{SAY} — refused · {what} {rev} names no commit here")
        ends.append(out.strip())
    missing = check_release_notes(notes, *ends, root)
    print("\n".join(f"MISSING {what}" for what in missing) if missing else f"{SAY} — the notes miss nothing")
    return 1 if missing else 0


def print_tag_notes(root, tag) -> int:
    """`cut --notes`: the notes of `tag`, then the landings and the versions of its span as they read now: the two inputs of the
    role that judges the notes."""
    rows = read_release_tags(root)
    at = next((i for i, r in enumerate(rows) if r["tag"] == tag), None)
    if at is None:
        raise govkit.Refusal(f"{SAY} — refused · {tag} is no release tag of this clone")
    print(run_git(root, "for-each-ref", "--format=%(contents)", TAG_REFS + tag)[1].rstrip("\n"))
    prev = rows[at - 1]["sha"] if at else None
    span = derive_cut_span(root, prev, rows[at]["sha"])
    print(f"\n{SAY} — the span {span['base'][:8]}..{span['head'][:8]} as it reads now")
    print(derive_release_notes(prev, rows[at]["sha"], root, span=span).split("\n\n", 1)[1], end="")
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="govkit.py cut", allow_abbrev=False)
    ap.add_argument("--tip")
    ap.add_argument("--tick", action="store_true")
    ap.add_argument("--check")
    ap.add_argument("--prev")
    ap.add_argument("--head")
    ap.add_argument("--notes")
    return ap


def main_cut(root, argv) -> int:
    """`govkit.py cut <argv>` in the repository `root` -> the exit; a Refusal where the call has another shape."""
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            args = build_parser().parse_args(argv)
        except SystemExit:
            args = None
    given = {k for k, v in vars(args).items() if v is not None and v is not False} if args else {""}
    shape = "cut takes nothing, --tip <sha>, --tick, --check <file> --prev <rev> --head <rev>, or --notes <tag>"
    if given == {"tick"}:
        return run_cut_tick(root)
    if given == {"check", "prev", "head"}:
        return print_notes_check(root, args.check, args.prev, args.head)
    if given == {"notes"}:
        return print_tag_notes(root, args.notes)
    if given <= {"tip"}:
        return run_cut(root, args.tip)
    raise govkit.Refusal(shape)


# --------------------------------------------------------------------------------------------- the fixture
#: The scratch world's tool root, never this tree's own name for it, its remote and the one kit whose version moves.
FX_PREFIX, FX_REMOTE, FX_KIT = "kits", "fx-hub", "demo"
FX_NOW = datetime.datetime(2026, 11, 3, 12, tzinfo=datetime.timezone.utc)   # a Tuesday, so the next days are its ISO week's
FX_BUILD, FX_UNITS = "dExample", "TOOL-dExample-1 TOOL-dExample-2"
FX_EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
#: Each key the unattended driver says a line about where a project leaves it out: the reader takes the last line it is told.
FX_CONF = "".join(f'{key}="{value}"\n' for key, value in (
    ("MEMORY_ROOT", "memory"), ("RUN_CLAIMS", "on"), ("RESUME_STALE_BOUND", "5400"), ("UNIT_STALL_BOUND", "1800"), ("GATE_CMD", "true"),
    ("GATE_BOUND", "3600"), ("GATE_WALL", "21600"), ("LANDER", "echo land"), ("LANDER_MODE", "primary"), ("BYPASS_BAN", "--no-verify")))
#: The world's registry, the one step it declares for every install, and where they and gov's receipt lie in it.
FX_REGISTRY = f'[[entry]]\nid = "{FX_KIT}"\ndescriptor = "{{prefix}}/{FX_KIT}/kit.toml"\n'
FX_STEP_ID = "world/first"
FX_STEP_ROW = '[[upgrade]]\nid = "%s"\nup = ["python", "-c", "0"]\ndown = ["python", "-c", "0"]\nwitness = ["python", "-c", "0"]\nsurfaces = []\nneeds-target = false\n'
FX_REGISTRY_AT, FX_STEPS_AT = (f"{FX_PREFIX}/{KIT.name}/{name}" for name in (govkit.REGISTRY_NAME, govkit.upgrade_steps.STEPS_FILE))
FX_RECEIPT_AT = govkit.upgrade_steps.GOV_RECEIPT
#: A hook of the clone that, at its first push, makes the tag that push asks for on the remote: the number taken by another cut.
FX_TAKER = """#!/bin/sh
[ -e "%(mark)s" ] && exit 0
: > "%(mark)s"
exec git --git-dir="%(hub)s" update-ref refs/tags/%(tag)s %(tag-object)s
"""


class ReleaseWorld:
    """One case's bare remote and its clone, which holds a registry of one kit, and what the case checks."""

    def __init__(self, case, top):
        self.case, self.top, self.misses = case, pathlib.Path(top), []
        self.hub, self.root, self.clone_hooks = self.top / "o.git", self.top / "c", self.top / "on-push"
        run_git(self.top, "init", "-q", "--bare", "-b", "main", str(self.hub))
        run_git(self.top, "init", "-q", "-b", "main", str(self.root))
        for key, value in (("user.email", "cut@fixture.invalid"), ("user.name", "cut fixture"), ("core.autocrlf", "false"),
                           ("commit.gpgsign", "false"), ("core.hooksPath", self.clone_hooks.as_posix())):
            run_git(self.root, "config", key, value)
        run_git(self.hub, "config", "core.hooksPath", "hooks")   # its own, so a machine-wide setting never names the folder a case writes
        self.clone_hooks.mkdir()
        self.write_files({
            ".unattended.conf": FX_CONF,
            FX_REGISTRY_AT: FX_REGISTRY,
            f"{FX_PREFIX}/{FX_KIT}/kit.toml": f'id = "{FX_KIT}"\nhome = "{FX_KIT}"\n'
                                              'version_from = { file = "demo.py", pattern = "^KIT_DEMO_VERSION = " }\n'})
        run_git(self.root, "remote", "add", FX_REMOTE, str(self.hub))
        self.commits = [self.write_commit("1.0")]
        run_git(self.root, "remote", "set-head", FX_REMOTE, "-a")

    def write_files(self, files):
        for rel, text in files.items():
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_text(text, encoding="utf-8", newline="\n")

    def write_gov_first(self, *rows, declared=(FX_STEP_ID,), retired="", **fields):
        """In the work tree alone: the steps the world declares, and gov's own receipt, in source mode where `fields` say nothing else, that
        lists `rows`, each an id and its state. With no row it lists each declared step applied."""
        listed = [{"id": sid, "introduced": None, "state": state, **({"failure": "up exited 1"} if state == "failed" else {})}
                  for sid, state in rows or [(sid, "applied") for sid in declared]]
        self.write_files({FX_STEPS_AT: "\n".join(FX_STEP_ROW % sid for sid in declared), FX_REGISTRY_AT: FX_REGISTRY + retired,
                          FX_RECEIPT_AT: json.dumps({"schema": 4, "mode": "source", "steps": listed, **fields}) + "\n"})

    def write_commit(self, version="", policy="", push=True):
        """One commit on the default branch, pushed unless `push` says not yet: the kit at `version`, `policy` the landed policy file where given -> its sha."""
        self.write_files({**({f"{FX_PREFIX}/{FX_KIT}/demo.py": f'KIT_DEMO_VERSION = "{version}"\n'} if version else {}),
                          **({".governance/policy.toml": policy} if policy else {})})
        run_git(self.root, "add", "-A")
        run_git(self.root, "commit", "-q", "--allow-empty", "-m", "a commit")
        if push:
            run_git(self.root, "push", "-q", FX_REMOTE, "main")
        return run_git(self.root, "rev-parse", "HEAD")[1].strip()

    def write_landing(self, version="", build=FX_BUILD, units=FX_UNITS, sha=None):
        """A commit, or `sha`, with a landing record on the remote, its fields the ones the loop kit declares -> its sha."""
        sha = sha or self.write_commit(version)
        source = pathlib.Path(govkit.resolve_kit_dir("loop", "deploy_items.py", KIT)) / "deploy_items.py"
        fields = ast.literal_eval(re.search(r"^LANDING_FIELDS = (\(.*?\))$", source.read_text(encoding="utf-8"), re.M | re.S)[1])
        held = {"sha": sha, "builds": build, "units": units, "outcome": "landed-gated", "pre-push": "plant", "core": "green",
                "closes": "at-landing"}
        body = f"gov-landing {sha}\n\n" + "".join(f"{k}: {held.get(k, '-')}\n" for k in fields)
        at = run_git(self.root, "commit-tree", FX_EMPTY_TREE, text=body)[1].strip()
        run_git(self.root, "push", "-q", FX_REMOTE, f"{at}:{LANDING_REFS}{sha}")
        return sha

    def read_planted_record(self, _root, sha):
        """The stand-in for `read_landing_record` of a case that is about something else: the record, read off the remote itself."""
        body = run_git(self.hub, "log", "-1", "--format=%B", LANDING_REFS + sha)[1]
        return dict(ln.split(": ", 1) for ln in body.splitlines() if ": " in ln)

    def write_binding(self):
        """This session's binding on the fleet tag its user name maps to, without which the record door takes no mail of it."""
        rc, out, err = run_kit_verb(self.root, "runtime", "session_binding.py", "set", os.environ["CLAUDE_CODE_SESSION_ID"], "node", "a")
        self.check("the session is bound", rc == 0, out + err)

    def write_answer(self, option):
        """The owner's answer `option` to the one open `kits-cut` item, by the runtime kit's own verb past a planted terminal proof."""
        rc, out, _err = run_kit_verb(self.root, "runtime", "owner_items.py", "read", ITEM_KIND, ITEM_SLUG)
        item = next((ln.split("\t")[0] for ln in out.splitlines() if ln.endswith("\t-")), "")
        proven = ("import sys; sys.path.insert(0, sys.argv[1]); import owner_items; owner_items.profile.check_terminal_proof = "
                  "lambda: 'tty-cli'; sys.exit(owner_items.main(['answer', *sys.argv[2:]]))")
        home = govkit.resolve_kit_dir("runtime", "owner_items.py", KIT)
        p = subprocess.run([sys.executable, "-B", "-c", proven, str(home), item, option], cwd=self.root,
                           capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
        self.check(f"the answer {option} is posted", p.returncode == 0, p.stdout[-300:] + p.stderr[-300:])

    def write_tag(self, tag, sha, *flags):
        run_git(self.root, "tag", *(flags or ("-a", "-m", "notes")), tag, sha)

    def read_hub_tags(self):
        """`{tag: (its object's type, the commit it tags)}` of the remote's release tags."""
        out = run_git(self.hub, "for-each-ref", "--format=%(refname)%09%(objecttype)%09%(*objectname)", TAG_GLOB)[1]
        return {ref.removeprefix(TAG_REFS): (kind, sha) for ref, kind, sha in (ln.split("\t") for ln in out.splitlines())}

    def run_command(self, *argv):
        """`(exit, what it said)` of `govkit.py cut <argv>` through the deployer's own dispatch, this world its checkout."""
        with mock.patch.object(govkit, "repo_root", lambda: self.root):
            return self.run_caught(lambda: govkit.main(["cut", *argv]))

    def run_tick(self, days=0):
        return self.run_caught(lambda: run_cut_tick(self.root, FX_NOW + datetime.timedelta(days=days)))

    def run_caught(self, act):
        said = io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            try:
                rc = act()
            except govkit.Refusal as exc:
                rc = 2
                print(exc)
        print(textwrap.indent(said.getvalue().rstrip() or "(nothing)", "    "))
        return rc, said.getvalue()

    def check(self, what, ok, seen=""):
        print(f"  {'ok' if ok else 'MISSED'} · {what}" + ("" if ok else f" · {seen}"))
        if not ok:
            self.misses.append(what)


def check_tags_case(w):
    """AC1, and a tag whose number is two digits, one with no date and one off the line."""
    import shims
    w.check("a repository with no release tag answers empty", read_release_tags(w.root) == [] == shims.read_releases(w.root))
    second, third = w.write_commit("1.1"), w.write_commit("1.2")
    off = run_git(w.root, "commit-tree", FX_EMPTY_TREE, text="off the line")[1].strip()
    for tag, sha, *flags in (("archive/old", second), ("gov/v2026-10-30.1", third, "--no-sign"), ("gov/v2026-10-30.2", third),
                             ("gov/v2026-10-23.10", second), ("gov/v2026-99-99.1", second), ("gov/v2026-10-31.1", off)):
        w.write_tag(tag, sha, *flags)
    rows = []
    rc, said = w.run_caught(lambda: rows.extend(read_release_tags(w.root)))
    w.check("the two annotated tags on the line, in date order", [(r["tag"], r["sha"], r["n"]) for r in rows] == [
        ("gov/v2026-10-23.10", second, 10), ("gov/v2026-10-30.2", third, 2)], rows)
    w.check("each skipped tag is named with its cause, and archive/old is not read", all(x in said for x in (
        "gov/v2026-10-30.1 · a lightweight tag", "gov/v2026-99-99.1 · 2026-99-99 is no date", f"gov/v2026-10-31.1 · {off[:8]} is not on"))
        and "archive" not in said, said)
    w.check("shims.read_releases answers their commits, oldest first", shims.read_releases(w.root) == [second, third])
    run_git(w.root, "push", "-q", FX_REMOTE, "refs/tags/gov/*:refs/tags/gov/*")
    run_git(w.top, "clone", "-q", "--no-tags", str(w.hub), str(w.top / "walk"))
    w.check("a --no-tags clone, the upgrade walk's, still reads none", shims.read_releases(w.top / "walk") == [] and w.read_hub_tags() != {})


def check_span_first_case(w):
    """AC2, its first half, read by the loop kit's own reader."""
    landed = w.write_landing("1.1")
    w.write_commit("1.2")
    head = w.write_commit("1.3")
    span = derive_cut_span(w.root, None, head)
    w.check("the span starts at the oldest record's first parent", (span["base"], span["first"], [g["sha"] for g in span["landings"]])
            == (w.commits[0], True, [landed]), span)
    w.check("the record's fields are the ones the reader printed", span["landings"][0]["units"] == FX_UNITS, span["landings"])


def check_span_none_case(w):
    """AC2: a tree with no landing record cuts nothing, and says so."""
    w.write_commit("1.1")
    rc, said = w.run_command()
    w.check("no record is no release", (rc, said.strip()) == (0, "cut — nothing landed") and not w.read_hub_tags(), (rc, said))


def check_span_dead_case(w):
    """AC2: a reader that did not answer, one that crashed and a remote that is gone each refuse the cut; a refused claim is left out."""
    sha = w.write_landing("1.1")
    for label, answer in (("a reader at exit 2", (2, f"landing — {sha[:8]} · dead probe · dark", "")),
                          ("a reader that crashed at exit 1", (1, "", "Traceback\nKeyError: 'x'")),
                          ("a reader at exit 0 that printed no field", (0, "", ""))):
        with mock.patch.object(sys.modules[__name__], "run_kit_verb", lambda *_a, answer=answer: answer):
            rc, said = w.run_command()
        w.check(f"{label} refuses the cut", rc == 2 and "dead probe" in said and not w.read_hub_tags(), (rc, said))
    with mock.patch.object(sys.modules[__name__], "run_kit_verb", lambda *_a: (1, f"landing — {sha[:8]} · refused · forged", "")):
        rc, said = w.run_command()
    w.check("a refused claim is left out, with its line", rc == 0 and "landing left out" in said and "nothing landed" in said, (rc, said))
    run_git(w.root, "remote", "set-url", FX_REMOTE, str(w.top / "gone.git"))
    rc, said = w.run_command()
    w.check("a remote that is gone refuses the cut", rc == 2 and "dead probe" in said, (rc, said))


def check_notes_case(w):
    """AC3 and AC4: the notes of two landings and one version move, the same bytes twice, and what the check says of each line gone."""
    w.write_tag("gov/v2026-10-23.2", w.commits[0])
    first, second = w.write_landing("1.0"), w.write_landing("1.1", "dOther", "TOOL-dOther-4")
    with mock.patch.object(sys.modules[__name__], "read_landing_record", w.read_planted_record):
        prev, tag = w.commits[0], "gov/v2026-10-30.1"
        notes = derive_release_notes(prev, second, w.root, tag)
        w.check("the notes hold one line a landing and one a version", notes == (
            f"{tag}\n\nsince gov/v2026-10-23.2 at {prev[:8]}, through {second[:8]}\n\nlandings (2)\n"
            f"- {first[:8]} · {FX_BUILD} · {FX_UNITS} · landed-gated · core green\n"
            f"- {second[:8]} · dOther · TOOL-dOther-4 · landed-gated · core green\n\nkit versions (1)\n- {FX_KIT} 1.0 -> 1.1\n"), notes)
        w.check("two runs give the same bytes", notes == derive_release_notes(prev, second, w.root, tag))
        path = w.top / "notes.txt"
        for label, text, want in (("the notes whole", notes, (0, [])),
                                  ("a landing dropped", re.sub(rf"(?m)^- {first[:8]}.*\n", "", notes), (1, [f"MISSING {first[:8]}"])),
                                  ("a landing named inside another line alone", notes.replace(f"- {first[:8]} ·", f"- x {first[:8]} ·"),
                                   (1, [f"MISSING {first[:8]}"])),
                                  ("a kit's line dropped", notes.replace(f"- {FX_KIT} 1.0 -> 1.1\n", ""), (1, [f"MISSING {FX_KIT} 1.0 -> 1.1"]))):
            path.write_text(text, encoding="utf-8", newline="\n")
            rc, said = w.run_command("--check", str(path), "--prev", prev, "--head", second)
            w.check(f"--check over {label}", (rc, [ln for ln in said.splitlines() if ln.startswith("MISSING")]) == want, (rc, said))
    for argv in (("--check", str(path)), ("--tip", ""), ("--tick", "--tip", second), ("now",)):
        rc, said = w.run_command(*argv)
        w.check(f"cut {' '.join(argv)!r} is refused", rc == 2 and not w.read_hub_tags(), (rc, said))


def check_cut_case(w):
    """AC5 through the deployer's dispatch and the loop kit's own reader, `--notes`, and a second cut with nothing to say."""
    sha = w.write_landing("1.1")
    rc, said = w.run_command()
    tags = w.read_hub_tags()
    tag = next(iter(tags), "")
    w.check("one annotated tag is on the remote, at the tip", rc == 0 and list(tags.values()) == [("tag", sha)] and TAG_RE.fullmatch(tag), (rc, tags))
    held = run_git(w.hub, "cat-file", "tag", tag)[1].split("\n\n", 1)[-1]
    w.check("its message is the generator's notes, and what is known of each platform", held == derive_release_notes(None, sha, w.root, tag)
            + "\nplatforms (2)\n" + "".join(f"- {name} · unverified · no held record at {sha[:8]} or within 64 commits behind it\n"
                                            for name in ("windows-gitbash", "linux")), held)
    w.check("which the check passes", check_release_notes(held, w.commits[0], sha, w.root) == [])
    rc, said = w.run_command("--notes", tag)
    w.check("--notes prints the notes, then the span's landings", rc == 0 and said.startswith(tag) and said.count(f"- {sha[:8]} · ") == 2, said)
    rc, said = w.run_command()
    w.check("a second cut has nothing to cut", (rc, said.strip()) == (0, f"cut — nothing landed since {tag}") and len(w.read_hub_tags()) == 1, said)


def check_tag_taken_case(w):
    """AC6, its first half: the number taken between the read and the push, by a cut of an older landing."""
    first, second = w.write_landing("1.1"), w.write_landing("1.2")
    date = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    w.write_tag("planted", first)
    run_git(w.root, "push", "-q", FX_REMOTE, "planted:refs/planted/tag")
    hook = w.clone_hooks / "pre-push"
    hook.write_text(FX_TAKER % {"mark": (w.top / "mark").as_posix(), "hub": w.hub.as_posix(), "tag": f"gov/v{date}.1",
                                "tag-object": run_git(w.root, "rev-parse", "planted")[1].strip()}, encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    with mock.patch.object(sys.modules[__name__], "read_landing_record", w.read_planted_record):
        rc, said = w.run_command()
    tags = w.read_hub_tags()
    w.check("the next number is cut", rc == 0 and tags == {f"gov/v{date}.1": ("tag", first), f"gov/v{date}.2": ("tag", second)}, (rc, tags))
    held = run_git(w.hub, "cat-file", "tag", f"gov/v{date}.2")[1]
    w.check("its notes start at the tag now previous", f"since gov/v{date}.1 at {first[:8]}" in held and f"- {first[:8]}" not in held, held)


def check_tag_refused_case(w):
    """AC6, its second half: a push the remote refuses leaves no tag here, raises the item, and the item's decline is obeyed."""
    w.write_binding()
    sha = w.write_landing("1.1")
    hook = w.hub / run_git(w.hub, "rev-parse", "--git-path", "hooks")[1].strip() / "pre-receive"
    hook.write_text("#!/bin/sh\nwhile read -r _old _new ref; do case $ref in refs/tags/*) echo 'no tags here'; exit 1 ;; esac; done\n",
                    encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    with mock.patch.object(sys.modules[__name__], "read_landing_record", w.read_planted_record):
        rc, said = w.run_command()
        w.check("a refused push is no release", rc == 1 and "git push exited" in said and not w.read_hub_tags()
                and read_release_tags(w.root) == [], (rc, said))
        items = read_cut_items(w.root)
        w.check("one owner item is raised for the commit", f"owner item — {ITEM_KIND} · {ITEM_SLUG}" in said
                and list(items) == [sha[:12]] and items[sha[:12]][1] is None, (said, items))
        hook.unlink()
        rc, said = w.run_tick()
        w.check("a tick holds while it is open", rc == 0 and "held · the owner item" in said and not w.read_hub_tags(), (rc, said))
        w.write_answer("retry")
        rc, said = w.run_tick()
        w.check("a tick cuts once it reads retry", rc == 0 and len(w.read_hub_tags()) == 1, (rc, said))


def check_cadence_case(w, value):
    """AC7 and AC8: one cadence value over its planted days, the landing reader stood in for and no owner item raised."""
    policy = f'[kits]\ncadence = "{value}"\n'
    w.write_commit(policy=policy)
    with mock.patch.object(sys.modules[__name__], "read_landing_record", w.read_planted_record), \
            mock.patch.object(sys.modules[__name__], "read_cut_items", lambda _root: {}):
        rc, said = w.run_tick()
        w.check("a period with no landing cuts nothing", rc == 0 and "nothing landed" in said and not w.read_hub_tags(), (rc, said))
        if value == "every-landing":
            landed = [w.write_landing(f"1.{n}") for n in (1, 2, 3)]
            w.write_commit("1.4")
            for label in ("three landings make three tags, oldest first, each on its own commit", "a second tick makes none"):
                w.run_tick()
                w.check(label, w.read_hub_tags() == {f"gov/v2026-11-03.{n}": ("tag", sha) for n, sha in enumerate(landed, 1)}, w.read_hub_tags())
            return
        w.write_landing("1.1")
        w.run_tick()
        w.check("a landing is cut", len(w.read_hub_tags()) == 1, w.read_hub_tags())
        w.write_landing("1.2")
        rc, said = w.run_tick(0 if value == "daily" else 3)
        w.check("the same period cuts once, a new landing in it or not", "is witnessed by" in said and len(w.read_hub_tags()) == 1, said)
        w.run_tick(1 if value == "daily" else 7)
        w.check("the next period cuts again", len(w.read_hub_tags()) == 2, w.read_hub_tags())
        rc, said = w.run_tick(2 if value == "daily" else 14)
        w.check("and one with no landing cuts nothing", "nothing landed since" in said and len(w.read_hub_tags()) == 2, said)


def check_owner_case(w):
    """AC9 and AC10: under `owner-cut`, one item for the tip, its answer `cut` and its answer `decline`, through the real mailbox.
    The item's own date is the clock's, so the days here are counted from now."""
    now = datetime.datetime.now(datetime.timezone.utc)

    def run_day(days=0):
        return w.run_caught(lambda: run_cut_tick(w.root, now + datetime.timedelta(days=days)))
    w.write_binding()
    w.write_commit(policy='[kits]\ncadence = "owner-cut"\n')
    with mock.patch.object(sys.modules[__name__], "read_landing_record", w.read_planted_record):
        sha = w.write_landing("1.1")
        rc, said = run_day()
        w.check("one item opens for the tip, and no tag", rc == 0 and said.count("mail — posted") == 1 and not w.read_hub_tags(), (rc, said))
        if w.case == "cadence-owner":
            rc, said = run_day()
            w.check("a second tick opens none", rc == 0 and f"held · the owner item of {sha[:8]}" in said and "mail" not in said, (rc, said))
            w.write_landing("1.2")
            w.write_answer("cut")
            rc, said = run_day()
            w.check("the answer cut tags the commit it was asked of, though a later one landed", rc == 0
                    and list(w.read_hub_tags().values()) == [("tag", sha)], (rc, w.read_hub_tags()))
            rc, said = run_day()
            w.check("the later one waits for the next watch period", "asked in" in said and "mail" not in said, said)
            return
        w.write_answer(ITEM_STOP)
        rc, said = run_day(1)
        w.check("a declined commit is neither asked again nor cut", rc == 0 and "declined" in said and "mail" not in said
                and not w.read_hub_tags(), (rc, said))
        later = w.write_landing("1.2")
        rc, said = run_day(1)
        w.check("a later landing opens one item for the new tip", rc == 0 and set(read_cut_items(w.root)) == {sha[:12], later[:12]}
                and not w.read_hub_tags(), (rc, said))
        w.check("a cadence outside its set refuses", w.run_caught(lambda: derive_cut_due("hourly", "daily", now, w.root))[0] == 2)


def check_gov_first_case(w):
    """DEPL-dShippedRelease-18 AC1 to AC6: what `gov-first` says of a commit, whole line and exit, while the work tree says the opposite;
    then the cut of the commit with no record, of the red one and of the green tip."""
    steps, receipt, first = govkit.upgrade_steps, w.root / FX_RECEIPT_AT, (FX_STEP_ID, "applied")
    old = f'\n[[retired]]\nid = "world/old"\nsuccessor = "{FX_STEP_ID}"\nsurfaces = []\n'
    unlisted, undeclared = "declared, and gov's receipt does not list it", "listed in gov's receipt, and no row declares it nor retires it"
    done = "green · every step declared there is listed applied, 1 in all"
    shas = {}
    for label, plant, want in (
            ("no receipt", None, f"absent · it holds no {FX_RECEIPT_AT}"),
            ("a receipt that is no JSON", "none", f"absent · its {FX_RECEIPT_AT} does not parse: Expecting value: line 1 column 1 (char 0)"),
            ("a receipt that is a list", "[]", f"absent · its {FX_RECEIPT_AT} is no source-mode receipt"),
            ("an adopter's receipt", {"mode": None}, f"absent · its {FX_RECEIPT_AT} is no source-mode receipt"),
            ("a receipt whose rows its reader refuses", {"steps": "none"}, f"absent · its {FX_RECEIPT_AT} does not read: a schema-4 receipt's "
                                                                           "`steps` is str, and schema 4 requires a list"),
            ("a receipt that lists no step", {"steps": []}, f"absent · its {FX_RECEIPT_AT} lists no step"),
            ("a failed step", {"rows": [(FX_STEP_ID, "failed")]}, f"red · {FX_STEP_ID}: listed failed in gov's receipt, not applied"),
            ("a declared step it does not list", {"declared": (FX_STEP_ID, "world/second"), "rows": [first]}, f"red · world/second: {unlisted}"),
            ("a listed step nothing declares", {"rows": [first, ("world/old", "applied")]}, f"red · world/old: {undeclared}"),
            ("that step, retired", {"rows": [first, ("world/old", "applied")], "retired": old}, done),
            ("each declared step applied", {}, done)):
        if isinstance(plant, dict):
            w.write_gov_first(*plant.get("rows", ()), **{k: v for k, v in plant.items() if k != "rows"})
        elif plant is None:
            receipt.unlink()
        else:
            w.write_files({FX_RECEIPT_AT: plant})
        shas[label] = sha = w.write_commit(push=False)
        if want == done:
            receipt.unlink()   # the work tree now says the opposite of the commit, one way or the other
        else:
            w.write_gov_first()
        got = w.run_caught(lambda sha=sha: steps.cmd_gov_first(w.root, sha))
        w.check(f"{label} reads {want.split()[0]}", got == (0 if want == done else 1, f"gov first — {sha[:8]} · {want}\n"), got)
    w.write_gov_first()
    w.write_files({FX_STEPS_AT: '[[upgrade]]\nid = "world/first"\nname = "x"\n'})
    sha = w.write_commit(push=False)
    w.write_gov_first()
    got = w.run_caught(lambda: steps.cmd_gov_first(w.root, sha))
    w.check("step rows that do not read there are refused by their reader", got == (2, f"{FX_STEPS_AT} [[upgrade]] row 1 key name: not a key of "
            f"the step grammar ({', '.join(steps.STEP_KEYS)})\n"), got)
    here = next(p for p in KIT.parents if (p / ".git").exists())
    got = w.run_caught(lambda: steps.main(["gov-first", "HEAD"]))
    w.check("the verb is the program's own", got == w.run_caught(lambda: steps.cmd_gov_first(here, "HEAD")) and got[1].count("\n") == 1, got)
    got = w.run_caught(lambda: steps.main(["gov-first", "no-such-commit"]))
    w.check("a name of no commit is refused", got == (2, f"upgrade-steps: 'no-such-commit' names no commit in {here.as_posix()}\n"), got)

    w.write_binding()
    absent, red, green = w.write_landing(sha=shas["no receipt"]), w.write_landing(sha=shas["a failed step"]), w.write_landing("1.1")
    me, raised = sys.modules[__name__], []
    line = "cut refused — %s has no green gov-first record: %s"
    with mock.patch.object(me, "read_landing_record", w.read_planted_record):
        with mock.patch.object(me, "derive_release_notes", side_effect=AssertionError("the notes were derived first")):
            w.write_gov_first()
            rc, said = w.run_command("--tip", absent)
            items = read_cut_items(w.root)
            w.check("a commit with no record is not cut", rc == 1 and said.splitlines()[0] == line % (absent[:8], f"it holds no {FX_RECEIPT_AT}"), (rc, said))
            w.check("it leaves no tag, here or on the remote, and one owner item", read_release_tags(w.root) == [] and not w.read_hub_tags()
                    and list(items) == [absent[:12]] and items[absent[:12]][1] is None, (said, items))
            with mock.patch.object(me, "write_cut_item", lambda *call: raised.append(call[1:])):
                rc, said = w.run_command("--tip", red)
            w.check("nor is a red one", (rc, said) == (1, line % (red[:8], f"{FX_STEP_ID}: listed failed in gov's receipt, not applied") + "\n")
                    and raised == [(("retry", "decline"), "decline", red)] and not w.read_hub_tags(), (rc, said, raised))
        receipt.unlink()
        rc, said = w.run_command()
    w.check("the green tip is cut, whatever the work tree says", rc == 0 and list(w.read_hub_tags().values()) == [("tag", green)]
            and [r["sha"] for r in read_release_tags(w.root)] == [green], (rc, said))


def check_platforms_case(w):
    """DEPL-dShippedRelease-26 AC9: under `ci` a red job, a job with no run and a reader that crashed each stop the cut, the red one alone
    with an owner item; under `held` the same reading is tagged, and the notes hold it."""
    me, answers, real, raised = sys.modules[__name__], w.top / "answers", run_kit_verb, []
    answers.mkdir()

    def run_answered(root, home, anchor, *argv):
        """The verb itself, the platforms' over saved answers of a hosted remote, whose address the reader asks for."""
        if anchor != "platform_matrix.py":
            return real(root, home, anchor, *argv)
        run_git(w.root, "remote", "set-url", FX_REMOTE, "https://github.com/fx/fx.git")
        try:
            return real(root, home, anchor, *argv, "--ci-rows", str(answers))
        finally:
            run_git(w.root, "remote", "set-url", FX_REMOTE, str(w.hub))

    def write_answers(sha, linux):
        """The run of `sha` as the host lists it, the bar step of the job of `linux` concluding so."""
        step = {"windows-gitbash": "success", "linux": linux}
        for name, body in ((f"actions_workflows_gov-bar.yml_runs_head_sha_{sha}_event_push_per_page_10", {"workflow_runs": [
                {"id": 7, "head_sha": sha, "event": "push", "path": ".github/workflows/gov-bar.yml", "status": "completed", "check_suite_id": 9}]}),
                           ("actions_runs_7_jobs_per_page_100", {"jobs": [
                               {"name": f"bar-{job}", "steps": [{"name": "the merge bar", "conclusion": said}]} for job, said in step.items()]}),
                           ("check-suites_9", {"app": {"slug": "github-actions"}})):
            (answers / f"{name}.json").write_text(json.dumps(body), encoding="utf-8")
    policy = '[platforms]\nverify = "%s"\n\n[verdict.remote]\ntrust = "app-only"\n'
    w.write_commit(policy=policy % "ci")
    sha = w.write_landing("1.1")
    line = f"cut refused — {sha[:8]} is not verified on each platform, and platforms.verify asks for it"
    with mock.patch.object(me, "read_landing_record", w.read_planted_record), mock.patch.object(me, "run_kit_verb", run_answered), \
            mock.patch.object(me, "write_cut_item", lambda *call: raised.append(call[1:])):
        rc, said = w.run_command()
        w.check("a landing whose run is not listed is not cut, and nobody is asked", rc == 1 and said.splitlines()[0] == line
                and said.count(" · unverified · ci ") == 2 and not w.read_hub_tags() and not raised, (rc, said, raised))
        write_answers(sha, "failure")
        rc, said = w.run_command()
        w.check("nor is one with a red job, and its owner is asked", rc == 1 and said.splitlines()[0] == line and "\nlinux · red · ci RED · " in said
                and not w.read_hub_tags() and raised == [(("retry", "decline"), "decline", sha)], (rc, said, raised))
        with mock.patch.object(me, "run_kit_verb", lambda *call: (1, "", "Traceback\nKeyError: 'x'") if call[2] == "platform_matrix.py"
                               else run_answered(*call)):
            rc, said = w.run_command()
        w.check("a reader that crashed refuses the cut", rc == 2 and f"the platforms at {sha[:8]} do not read, exit 1: KeyError: 'x'" in said
                and not w.read_hub_tags(), (rc, said))
        write_answers(sha, "success")
        rc, said = w.run_command()
        tag = next(iter(w.read_hub_tags()), "")
        held = run_git(w.hub, "cat-file", "tag", tag)[1]
        w.check("two green jobs are cut, and the notes say who verified them", rc == 0 and "\nplatforms (2)\n- windows-gitbash · verified · ci "
                "GREEN · run 7 of " in held and "\n- linux · verified · ci GREEN · run 7 of " in held, (rc, said, held))
        w.write_commit(policy=policy % "held")
        sha = w.write_landing("1.2")
        rc, said = w.run_command()
        tag = next((name for name, (_kind, at) in w.read_hub_tags().items() if at == sha), "")
        held = run_git(w.hub, "cat-file", "tag", tag)[1] if tag else ""
        w.check("under held a platform with no record is cut, and the notes say so", rc == 0
                and f"\n- linux · unverified · no held record at {sha[:8]} or within " in held, (rc, said, held))


def check_rows_case(w):
    """AC12: the rows of record read by their own programs over this tree, then the shipped cadence row run by a tick in an install
    at another prefix that holds no deployer."""
    tools = KIT.parent
    for label, home, anchor, *argv in (("the two items", "loop", "loop_lib.py", "--check"),
                                       ("the command row", "loop", "factories.py", "check-commands"),
                                       ("the kind row", "memory-tree", "record_kinds.py", "--check")):
        rc, out, err = run_kit_verb(KIT, home, anchor, *argv)
        w.check(f"{label} · {anchor} {argv[0]}", rc == 0, (rc, (out + err)[-300:]))
    target = w.root / FX_PREFIX
    govkit.upgrade_steps.remove_tree(target)
    shutil.copytree(tools, target, ignore=lambda at, names: [n for n in names if n in (KIT.name, "__pycache__", "fixtures")
                                                             or n.endswith(".test.sh") or n.startswith("selftest")])
    runtime = next(target.glob("*/cadence.py")).parent
    env = {**read_clean_env(), "GOV_TICK_HOST": "session-start", "GOV_SESSION_ID": "s-fx"}
    said = [subprocess.run([sys.executable, str(runtime / argv[0]), *argv[1:]], cwd=w.root, env=env, capture_output=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL) for argv in (("session_binding.py", "set", "s-fx", "node", "a"),
                                                                                    ("cadence.py", "tick"))]
    w.check("the tick of the shipped row prints the skip and is witnessed", "kits.cut — not installed: no deployer here" in said[1].stdout
            and "cadence — kits-cut " in said[1].stdout and "ran · exit 0 · landed" in said[1].stdout, (said[1].stdout, said[1].stderr[-400:]))


CASES = {"tags": check_tags_case, "span-first": check_span_first_case, "span-none": check_span_none_case, "span-dead": check_span_dead_case,
         "notes": check_notes_case, "cut": check_cut_case, "tag-taken": check_tag_taken_case, "tag-refused": check_tag_refused_case,
         "cadence-daily": lambda w: check_cadence_case(w, "daily"), "cadence-weekly": lambda w: check_cadence_case(w, "weekly"),
         "cadence-every-landing": lambda w: check_cadence_case(w, "every-landing"), "cadence-owner": check_owner_case,
         "cadence-declined": check_owner_case, "gov-first": check_gov_first_case, "platforms": check_platforms_case, "rows": check_rows_case}


def run_release_case(case) -> int:
    """One case in a world of its own -> 0 where every check held, else 1; its closing line says how long it took."""
    began = time.monotonic()
    env = {k: v for k, v in read_clean_env().items() if not k.startswith("GOV_") or k in ("GOV_BASH", "GOV_PYTHON")}
    env |= {"USERNAME": "daily-agent", "USER": "daily-agent", "CLAUDE_CODE_SESSION_ID": "s-fx", "GOV_RUNLOG": "0"}
    top = tempfile.mkdtemp(prefix="kr-")
    print(f"kit-release: case {case}")
    try:
        with mock.patch.dict(os.environ, env, clear=True):
            w = ReleaseWorld(case, top)
            w.write_gov_first()   # in every commit from here on, so a case about something else cuts a commit that has its record
            CASES[case](w)
    finally:
        govkit.upgrade_steps.remove_tree(top)
    print(f"kit-release: case {case} · {len(w.misses)} missed · {time.monotonic() - began:.0f} s")
    return 1 if w.misses else 0


def main(argv) -> int:
    if argv == ["--fixture", "--all"]:
        return max([run_release_case(case) for case in CASES])
    if len(argv) == 3 and argv[:2] == ["--fixture", "--case"] and argv[2] in CASES:
        return run_release_case(argv[2])
    print(f"usage: python kit_release.py --fixture --all | --fixture --case <{'|'.join(CASES)}>", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.modules["kit_release"] = sys.modules["__main__"]   # the deployer's dispatch imports this module by its name
    sys.exit(main(sys.argv[1:]))
