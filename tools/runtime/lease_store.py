#!/usr/bin/env python3
"""lease_store.py — the lease store point's conformance fixture, and the run host's store mode
(TOOL-dWellOiledMachine-55 S4-S6).

`point.lease-stores` has one adapter, `git-refs`: the unattended kit's lease verbs writing through its one
ref writer, `write_gov_ref`. This file grades a remote that adapter would write to, and tells the driver
what the host `run.host` names lets it write.

    python lease_store.py conform --remote <url> [--host <name>]
        one line per probe, `<probe> — pass` or `<probe> — fail · <why>`; exit 0 every probe passed,
        1 one failed, 2 a usage error or no scratch repository
    python lease_store.py mode
        `<host> TAB <refs|branch|none>` for the host `run.host` names, exit 0: `refs` where its row declares
        `custom-refs = true`, else its `fallback`; exit 2 with the reason on stderr where `run.host`, its row
        or the row's check does not answer. `unattended.sh`'s `derive_store_ref` reads it.

THE PROBES write scratch refs only, under `refs/gov/conform/<nonce>/` (the host probe's branch fallback
under `refs/heads/gov/conform/<nonce>/`), each a commit over the empty tree built in a scratch repository
of this process's own, and delete every one they wrote at the end:
- fence (`check_store_fence`): A creates a branch and its lease in one atomic push; B takes the lease over;
  A's `git push --atomic --force-with-lease=<lease>:<A's tip>` of the branch and a beat on that tip is
  rejected, the branch and B's lease unmoved; and the lander's `check_fence_beat`, read from
  `push-main.sh` beside this kit and run, refuses a beat equal to the lease tip before any push.
- tombstone (`check_store_tombstone`): C's claim queued against the absent lease it last fetched is refused
  once B has claimed the lease, and again once B's release left a `landed` tombstone, whose ref is still on
  the remote after the release.
- atomic-landing (`check_store_landing`): one atomic push of a branch, a lease beat with `renews: no` and a
  mail ref writes all three, and the lease's status still reads `live`; a refused push leaves the branch
  and the lease unmoved.
- host (`check_store_host`, under `--host`): a host row declaring `custom-refs = true` can push a scratch
  `refs/gov/` ref; one declaring `fallback = "branch"` a scratch `refs/heads/gov/` branch.

WHAT IT DOES NOT CHECK: the lease verbs' own epoch rule and record grammar, the unattended kit's suites';
a remote's behaviour under load or across a network partition; and whether the credential `auth-class`
names is the one the remote takes. A remote that refuses `--atomic` fails fence and atomic-landing.
"""
from __future__ import annotations

import os
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import remove_tree  # noqa: E402  the kit's read-only-safe tree removal
import facts  # noqa: E402
import hosts  # noqa: E402

GIT_BOUND = 60  # seconds one git call may take
CONFORM_NS = "refs/gov/conform"
LANDER = "push-main.sh"  # the lander, beside this kit at the tool root
GOV_ID = {"GIT_AUTHOR_NAME": "gov-claim", "GIT_AUTHOR_EMAIL": "gov-claim@invalid",
          "GIT_COMMITTER_NAME": "gov-claim", "GIT_COMMITTER_EMAIL": "gov-claim@invalid"}


def build_store_env():
    """This process's environment less every inherited `GIT_*` name, a hook's GIT_DIR among them, which would
    pin `git -C <scratch>` to the caller's repository; then the gov-claim identity and no prompt."""
    return {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, **GOV_ID,
            "GIT_TERMINAL_PROMPT": "0"}


def run_store_git(work, *args):
    """git in the scratch repository, bounded, never prompting -> CompletedProcess."""
    return subprocess.run(["git", "-C", str(work), "-c", "credential.interactive=never", *args],
                          stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=GIT_BOUND, env=build_store_env())


def build_store_commit(work, parent, body):
    """A commit over the empty tree, parented on `parent` where given, as `build_gov_commit` builds a lease
    record -> its sha."""
    tree = subprocess.run(["git", "-C", str(work), "mktree"], input="", capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=GIT_BOUND, env=build_store_env()).stdout.strip()
    p = run_store_git(work, "commit-tree", tree, *(["-p", parent] if parent else []), "-m", body)
    if p.returncode != 0 or not p.stdout.strip():
        raise RuntimeError(f"git commit-tree failed: {p.stderr.strip()}")
    return p.stdout.strip()


def build_lease_record(tail, holder, status, epoch, renews):
    return (f"gov-claim {tail}\n\nholder: {holder}\nstatus: {status}\nepoch: {epoch}\nkind: conform\n"
            f"renews: {renews}\n")


def add_store_refs(work, remote, specs, leases=(), atomic=False):
    """One `git push --porcelain` -> (ok, {ref: (flag, summary)}, why): `ok` where every named ref was
    accepted; `why` the first refused ref and its summary, else git's first `fatal:` or `error:` line."""
    argv = ["push", "--porcelain", *(["--atomic"] if atomic else []),
            *(f"--force-with-lease={r}:{e}" for r, e in leases), remote, *specs]
    p = run_store_git(work, *argv)
    res = {}
    for line in p.stdout.splitlines():
        f = line.rstrip("\r").split("\t")
        if len(f) >= 2 and ":" in f[1]:
            res[f[1].rsplit(":", 1)[1]] = (f[0][:1], f[2] if len(f) > 2 else "")
    wanted = [s.rsplit(":", 1)[1] for s in specs]
    ok = p.returncode == 0 and all(r in res and res[r][0] != "!" for r in wanted)
    why = next((f"{r} {res[r][1]}" for r in wanted if r in res and res[r][0] == "!"), "")
    if not why:
        why = next((ln.strip() for ln in p.stderr.splitlines() if ln.startswith(("fatal:", "error:"))),
                   f"git push exited {p.returncode}")
    return ok, res, why


def read_store_tips(work, remote, *patterns):
    """{ref: sha} the remote holds under `patterns`, by one `git ls-remote`."""
    p = run_store_git(work, "ls-remote", remote, *patterns)
    return {f[1]: f[0] for f in (ln.split("\t") for ln in p.stdout.splitlines()) if len(f) == 2}


def read_lander_check(path):
    """The text of `check_fence_beat` in the lander at `path`, its definition line through its closing
    brace -> the text, or "" where the lander or the function is absent."""
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")
    except OSError:
        return ""
    m = re.search(r"^check_fence_beat\(\) \{.*?^\}$", text, re.S | re.M)
    return m.group(0) if m else ""


def check_store_fence(work, remote, ns):
    lease, branch = f"{ns}/lease", f"{ns}/branch"
    b0 = build_store_commit(work, None, "conform branch 0")
    l1 = build_store_commit(work, None, build_lease_record(lease, "A", "live", 1, "yes"))
    ok, _res, why = add_store_refs(work, remote, [f"{b0}:{branch}", f"{l1}:{lease}"], [(lease, "")], atomic=True)
    if not ok:
        return f"the remote refused the atomic push of {branch} and {lease}: {why}"
    l2 = build_store_commit(work, l1, build_lease_record(lease, "B", "live", 2, "yes"))
    ok, _res, why = add_store_refs(work, remote, [f"{l2}:{lease}"], [(lease, l1)])
    if not ok:
        return f"B's take-over of {lease} was refused: {why}"
    b1 = build_store_commit(work, b0, "conform branch 1")
    beat = build_store_commit(work, l1, build_lease_record(lease, "A", "live", 1, "no"))
    ok, _res, _why = add_store_refs(work, remote, [f"{b1}:{branch}", f"{beat}:{lease}"], [(lease, l1)], atomic=True)
    tips = read_store_tips(work, remote, f"{ns}/*")
    if ok:
        return f"A's push fenced on the replaced tip {l1[:8]} landed"
    if tips.get(branch) != b0 or tips.get(lease) != l2:
        return f"A's refused push moved the branch or the lease: {branch} {tips.get(branch, '-')[:8]}, {lease} {tips.get(lease, '-')[:8]}"
    lander = HERE.parent / LANDER
    func = read_lander_check(lander)
    if not func:
        return f"no lander's check_fence_beat at {lander.as_posix()}, so an unchanged lease re-push is unchecked"
    try:
        bash = hosts.resolve_bash()
    except LookupError as exc:
        return f"no bash runs the lander's check_fence_beat: {exc}"
    p = subprocess.run([bash, "-c", func + '\ncheck_fence_beat "$1" "$2"', "_", l2, l2], cwd=work,
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=GIT_BOUND, env=build_store_env())
    if p.returncode == 0:
        return f"the lander's check_fence_beat admitted a beat equal to the lease tip {l2[:8]}"
    return None


def check_store_tombstone(work, remote, ns):
    lease = f"{ns}/tombstone"
    queued = build_store_commit(work, None, build_lease_record(lease, "C", "live", 1, "yes"))
    held = build_store_commit(work, None, build_lease_record(lease, "B", "live", 1, "yes"))
    ok, _res, why = add_store_refs(work, remote, [f"{held}:{lease}"], [(lease, "")])
    if not ok:
        return f"B's claim of {lease} was refused: {why}"
    ok, _res, _why = add_store_refs(work, remote, [f"{queued}:{lease}"], [(lease, "")])
    if ok:
        return f"the queued claim {queued[:8]} won over B's claim of {lease}"
    stone = build_store_commit(work, held, build_lease_record(lease, "B", "landed", 1, "-"))
    ok, _res, why = add_store_refs(work, remote, [f"{stone}:{lease}"], [(lease, held)])
    if not ok:
        return f"B's release of {lease} as landed was refused: {why}"
    ok, _res, _why = add_store_refs(work, remote, [f"{queued}:{lease}"], [(lease, "")])
    if ok:
        return f"the queued claim {queued[:8]} won over the tombstone of {lease}, which the store pruned"
    if read_store_tips(work, remote, lease).get(lease) != stone:
        return f"the tombstone's ref {lease} is not on the remote after the release"
    return None


def check_store_landing(work, remote, ns):
    lease, branch, mail = f"{ns}/landing-lease", f"{ns}/landing-branch", f"{ns}/mail"
    b0 = build_store_commit(work, None, "conform landing branch 0")
    l1 = build_store_commit(work, None, build_lease_record(lease, "A", "live", 1, "yes"))
    ok, _res, why = add_store_refs(work, remote, [f"{b0}:{branch}", f"{l1}:{lease}"], [(lease, "")], atomic=True)
    if not ok:
        return f"the remote refused the atomic push of {branch} and {lease}: {why}"
    b1 = build_store_commit(work, b0, "conform landing branch 1")
    beat = build_store_commit(work, l1, build_lease_record(lease, "A", "live", 1, "no"))
    note = build_store_commit(work, None, "conform mail: landed")
    ok, _res, why = add_store_refs(work, remote, [f"{b1}:{branch}", f"{beat}:{lease}", f"{note}:{mail}"],
                                   [(lease, l1)], atomic=True)
    tips = read_store_tips(work, remote, f"{ns}/*")
    if not ok:
        moved = [r for r, was in ((branch, b0), (lease, l1)) if tips.get(r) != was]
        if moved:
            return f"not atomic: {' and '.join(moved)} moved while the remote refused the push: {why}"
        return f"the remote refused the landing push: {why}; ls-remote shows the branch and the lease unmoved"
    if (tips.get(branch), tips.get(lease), tips.get(mail)) != (b1, beat, note):
        return "the landing push reported all three written and ls-remote does not show them"
    body = run_store_git(work, "cat-file", "commit", tips[lease]).stdout
    if "\nstatus: live\n" not in body or "\nrenews: no\n" not in body:
        return f"the lease {lease} does not read live with renews: no after the landing"
    return None


def check_store_host(work, remote, ns, name, rows=None):
    """The host probe: `rows` the host rows, `hosts.read_host_rows()` by default."""
    rows = hosts.read_host_rows() if rows is None else rows
    row = next((r for r in rows if r.get("name") == name), None)
    if row is None:
        return f"no [[adapter]] at {hosts.POINT} names {name}"
    why = hosts.check_host_row(row)
    if why:
        return f"{name}'s row is refused: {why}"
    if row["custom-refs"]:
        ref, claim = f"{ns}/host", "custom-refs"
    elif row["fallback"] == "branch":
        ref, claim = "refs/heads/gov/conform/" + ns.rsplit("/", 1)[1] + "/host", "the branch fallback"
    else:
        return None  # `fallback = "none"` writes nothing, so there is nothing to push
    c = build_store_commit(work, None, f"conform host {name}")
    ok, _res, _why = add_store_refs(work, remote, [f"{c}:{ref}"], [(ref, "")])
    if not ok:
        return f"{name} declares {claim} and the remote refused {ref}"
    return None


def remove_store_refs(work, remote, ns):
    """Delete every scratch ref the probes wrote, both namespaces; a refused delete is left."""
    refs = list(read_store_tips(work, remote, f"{ns}/*", "refs/heads/gov/conform/" + ns.rsplit("/", 1)[1] + "/*"))
    if refs:
        run_store_git(work, "push", "--porcelain", remote, *(f":{r}" for r in refs))


def run_conform(remote, host=None, rows=None):
    """The `conform` verb -> its exit code; one line per probe."""
    work = pathlib.Path(tempfile.mkdtemp(prefix="ls-"))
    try:
        if run_store_git(work, "init", "-q").returncode != 0:
            print("lease-store: the scratch repository could not be created", file=sys.stderr)
            return 2
        ns = f"{CONFORM_NS}/{os.urandom(4).hex()}"
        probes = [("fence", check_store_fence), ("tombstone", check_store_tombstone),
                  ("atomic-landing", check_store_landing)]
        failed = 0
        try:
            for name, probe in probes:
                try:
                    why = probe(work, remote, ns)
                except (OSError, RuntimeError, subprocess.TimeoutExpired) as exc:
                    why = f"{type(exc).__name__}: {exc}"
                failed += why is not None
                print(f"{name} — pass" if why is None else f"{name} — fail · {why}")
            if host is not None:
                try:
                    why = check_store_host(work, remote, ns, host, rows)
                except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
                    why = f"{type(exc).__name__}: {exc}"
                failed += why is not None
                print("host — pass" if why is None else f"host — fail · {why}")
        finally:
            try:
                remove_store_refs(work, remote, ns)
            except (OSError, subprocess.TimeoutExpired):
                pass
        return 1 if failed else 0
    finally:
        remove_tree(work)


def read_store_mode(root="."):
    """-> (host, mode, why): the host `run.host` names, and `refs`, `branch` or `none`, or a reason."""
    name, why = facts.read_run_host(root)
    if why:
        return "", "", why
    row = next((r for r in hosts.read_host_rows() if r.get("name") == name), None)
    if row is None:
        return name, "", f"run.host {name} has no row at {hosts.POINT}"
    why = hosts.check_host_row(row)
    if why:
        return name, "", f"run.host {name}'s row is refused: {why}"
    return name, "refs" if row["custom-refs"] else row["fallback"], ""


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv == ["mode"]:
        try:
            name, mode, why = read_store_mode()
        except (OSError, ValueError) as exc:  # a TOMLDecodeError is a ValueError
            name, mode, why = "", "", f"the host registry is unreadable: {exc}"
        if why:
            print(f"lease-store: {why}", file=sys.stderr)
            return 2
        print(f"{name}\t{mode}")
        return 0
    if argv[:1] == ["conform"] and len(argv) in (3, 5) and argv[1] == "--remote" and argv[2]:
        if len(argv) == 5 and (argv[3] != "--host" or not argv[4]):
            argv = []
        else:
            return run_conform(argv[2], argv[4] if len(argv) == 5 else None)
    print("usage: python lease_store.py conform --remote <url> [--host <name>] | mode", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
