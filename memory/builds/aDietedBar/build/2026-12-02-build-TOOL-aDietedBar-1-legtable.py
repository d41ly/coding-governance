# **Serves:** research TOOL-aDietedBar-1
# **Caused-by:** TOOL-aDietedBar-3
"""Join the gate ledgers of the measured runs with the leg manifest into one per-leg table.

    python <this file> <manifest> <out.tsv> <label>=<ledger.tsv>... [oct=<aMeteredSweep legs.tsv>]

A ledger row is `<leg> TAB <seconds> TAB <verdict> ...`, the run-gates runner's own. A leg a run
did not execute reads `-`. Rows are ordered by the first ledger's seconds, costliest first.
"""
import json
import sys


def read_ledger(path, run=None):
    out = {}
    for line in open(path, encoding="utf-8"):
        r = line.rstrip("\n").split("\t")
        if len(r) < 3 or r[0].startswith("#") or r[0] == "secs":
            continue
        if run and (len(r) < 6 or r[5] != run):
            continue
        out[r[0]] = (float(r[1]), r[2])
    return out


def read_oct(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        r = line.rstrip("\n").split("\t")
        if line.startswith("#") or r[0] == "secs":
            continue
        out[r[1]] = (float(r[0]), r[7])
    return out


def main(argv):
    manifest, dest, sources = argv[1], argv[2], argv[3:]
    legs = json.load(open(manifest, encoding="utf-8"))
    legs = legs["legs"] if isinstance(legs, dict) else legs
    runs = []
    for s in sources:
        label, path = s.split("=", 1)
        run = None
        if "@" in path:
            path, run = path.split("@", 1)
        runs.append((label, read_oct(path) if label == "oct07" else read_ledger(path, run)))
    first = runs[0][1]
    rows = sorted(legs, key=lambda l: -first.get(l["name"], (-1, ""))[0])
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        # the table carries this file's own two binding lines, read back so they are spelled once
        fh.write("".join(open(__file__, encoding="utf-8").readlines()[:2]))
        fh.write("# Per-leg seconds and verdict of each measured run, joined to tools/gate-legs.json. Rows by the -legtable.py beside this file.\n")
        head = ["leg", "chunk", "subject", "guarded", "pass_leg", "ceiling"]
        for label, _ in runs:
            head += [label + "_s", label + "_verdict"]
        fh.write("\t".join(head) + "\n")
        for l in rows:
            row = [l["name"], str(l.get("chunk", "")), l.get("subject", "repo"),
                   "yes" if l.get("guard") else "no", "yes" if l.get("pass_leg") else "no",
                   str(l.get("ceiling", ""))]
            for _, data in runs:
                sec, verdict = data.get(l["name"], (None, "-"))
                row += ["-" if sec is None else "%.1f" % sec, verdict]
            fh.write("\t".join(row) + "\n")
    for label, data in runs:
        print("%s: %d legs, %.0f leg-seconds, %d not ok" % (
            label, len(data), sum(v[0] for v in data.values()), sum(v[1] != "ok" for v in data.values())))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
