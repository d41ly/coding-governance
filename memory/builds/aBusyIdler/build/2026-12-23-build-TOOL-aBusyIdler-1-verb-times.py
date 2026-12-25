# **Serves:** research TOOL-aBusyIdler-1
# **Caused-by:** TOOL-aBusyIdler-1
"""Per-verb wall times from .git/runlog/driver.log: the before and after figures of aBusyIdler.

    python 2026-12-23-build-TOOL-aBusyIdler-1-verb-times.py <driver.log> [--slug S] [--since ISO] [--until ISO] [--by day|unit|rc]

Times are local. A call with no `ev=end` row was killed or still runs: it is counted, never timed.
"""
import argparse
import collections
import datetime
import statistics


def read_calls(path):
    """Each driver call of the log as one merged row, its start and end joined on `n`."""
    calls = {}
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            row = dict(f.split("=", 1) for f in line.rstrip("\n").split("\t") if "=" in f)
            if row.get("ev") in ("start", "end") and "n" in row:
                calls.setdefault(row["n"], {}).setdefault("t0", float(row["t"]))
                calls[row["n"]].update(row)
    return calls.values()


def main():
    """Print the count and the median, p90, maximum and total wall time per verb."""
    parser = argparse.ArgumentParser()
    parser.add_argument("log")
    parser.add_argument("--slug")
    parser.add_argument("--since", type=datetime.datetime.fromisoformat)
    parser.add_argument("--until", type=datetime.datetime.fromisoformat)
    parser.add_argument("--by", choices=["day", "unit", "rc"])
    args = parser.parse_args()
    times, unended = collections.defaultdict(list), collections.Counter()
    for call in read_calls(args.log):
        began = datetime.datetime.fromtimestamp(call["t0"])
        if (args.since and began < args.since) or (args.until and began > args.until):
            continue
        if args.slug and call.get("slug") != args.slug:
            continue
        key = call.get("verb", "?")
        if args.by:
            key += "/" + (began.date().isoformat() if args.by == "day" else call.get(args.by, "-"))
        if call.get("dur_us", "").isdigit():
            times[key].append(int(call["dur_us"]) / 1e6)
        else:
            unended[key] += 1
    assert times, "no ended call matched: check the log path, the slug and the window"
    print("key\tn\tno-end\tmedian_s\tp90_s\tmax_s\ttotal_min")
    for key, vals in sorted(times.items(), key=lambda kv: -sum(kv[1])):
        vals.sort()
        p90 = vals[min(len(vals) - 1, int(len(vals) * 0.9))]
        print("%s\t%d\t%d\t%.1f\t%.1f\t%.1f\t%.1f" % (
            key, len(vals), unended[key], statistics.median(vals), p90, vals[-1], sum(vals) / 60))


if __name__ == "__main__":
    main()
