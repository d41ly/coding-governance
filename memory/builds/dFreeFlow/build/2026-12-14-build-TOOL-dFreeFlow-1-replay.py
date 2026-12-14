#!/usr/bin/env python3
# **Serves:** journal TOOL-dFreeFlow-1
# **Caused-by:** TOOL-dFreeFlow-1
"""The dFreeFlow landing replay (owner: "Yes, replay it", 2026-12-14), after the lane-limit recipe and
dWitnessedBar's replay program.

    python <this file> plan <base>          # print OLD subject for each commit of <base>..HEAD; writes nothing
    python <this file> write <base> <map>   # write the replayed objects, print OLD NEW, write <map> as JSON
    python <this file> remap <map>          # remap cited commit hashes in every tracked memory/ text file

The pre-push RANGE half of routed_commits reads no waiver, and ecf7bbdb's `Red-fix:` trailer named
`lexicon naming predicates (verb offenders 1449 over pin 1448: spawn50)`, which is no leg of
tools/gate-legs.json. The replay rewrites that one trailer to the leg's exact name, keeping its detail as a body
line, and rewrites each later commit with `git hash-object -t commit -w` over its raw object: the same tree,
author and committer, its parent mapped, and the commit hashes its message cites remapped. No tree changes, so
HEAD's tree is identical to the original's.
"""
import json
import re
import subprocess
import sys

OLD_TRAILER = "Red-fix: lexicon naming predicates (verb offenders 1449 over pin 1448: spawn50)\n"
NEW_TRAILER = "Red-fix: lexicon naming predicates\n"
DETAIL = "The leg read verb offenders 1449 over pin 1448: spawn50.\n\n"
HEX = re.compile(r"(?<![0-9A-Za-z])[0-9a-f]{7,40}(?![0-9A-Za-z])")


def run_git(*a, inp=None):
    r = subprocess.run(["git", *a], input=inp, capture_output=True)
    if r.returncode:
        sys.exit("git %s failed: %s" % (" ".join(a), r.stderr.decode(errors="replace")))
    return r.stdout


def read_commits(base):
    return run_git("rev-list", "--reverse", "--topo-order", base + "..HEAD").decode().split()


def set_hashes(text, mapping):
    """Each hex token that prefixes exactly one rewritten commit becomes the same-length prefix of its new hash."""
    def derive_hash(m):
        t = m.group(0)
        hits = [o for o in mapping if o.startswith(t)]
        return mapping[hits[0]][:len(t)] if len(hits) == 1 else t
    return HEX.sub(derive_hash, text)


def write_replay(base, out):
    target = run_git("rev-parse", "--verify", "ecf7bbdb6^{commit}").decode().strip()
    mapping, started = {}, False
    for old in read_commits(base):
        raw = run_git("cat-file", "commit", old).decode("utf-8")
        if old == target:
            if OLD_TRAILER not in raw:
                sys.exit("the trailer to rewrite is not in %s" % old)
            raw = raw.replace(OLD_TRAILER, NEW_TRAILER, 1)
            head, _, tail = raw.rpartition("\n\n" + NEW_TRAILER)
            raw = head + "\n\n" + DETAIL + NEW_TRAILER + tail
            started = True
        if not started:
            continue
        hdr, _, msg = raw.partition("\n\n")
        hdr = "\n".join(("parent " + mapping.get(l[7:], l[7:])) if l.startswith("parent ") else l
                        for l in hdr.split("\n"))
        msg = set_hashes(msg, mapping)
        new = run_git("hash-object", "-t", "commit", "-w", "--stdin", inp=(hdr + "\n\n" + msg).encode("utf-8"))
        mapping[old] = new.decode().strip()
        print(old[:12], mapping[old][:12], raw.partition("\n\n")[2].split("\n", 1)[0][:70])
    json.dump(mapping, open(out, "w", encoding="utf-8"), indent=1)


def set_records(path):
    mapping = json.load(open(path, encoding="utf-8"))
    files = run_git("ls-files", "-z", "memory/").decode("utf-8").split("\0")
    changed = 0
    for f in filter(None, files):
        try:
            data = open(f, "rb").read()
            text = data.decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        new = set_hashes(text, mapping)
        if new != text:
            open(f, "wb").write(new.encode("utf-8"))
            changed += 1
            print("remapped", f)
    print("remapped %d file(s)" % changed)


if __name__ == "__main__":
    verb = sys.argv[1]
    if verb == "plan":
        for c in read_commits(sys.argv[2]):
            print(c[:12], run_git("log", "-1", "--format=%s", c).decode().strip()[:80])
    elif verb == "write":
        write_replay(sys.argv[2], sys.argv[3])
    elif verb == "remap":
        set_records(sys.argv[2])
    else:
        sys.exit("usage: plan <base> | write <base> <map> | remap <map>")
