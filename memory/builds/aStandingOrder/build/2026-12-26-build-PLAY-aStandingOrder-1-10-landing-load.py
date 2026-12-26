# **Serves:** log PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
# **Caused-by:** PLAY-aStandingOrder-1
"""landing-load.py: how long this node's whole merge bars take and how often they go green (PLAY-aStandingOrder-1).

    python landing-load.py <git common dir> <since, YYYY-MM-DD>
Reads `runlog/gates.log`. A whole bar is a run that ran at least 100 legs. Its wall is its log time less its start."""
import datetime as D, pathlib, statistics as st, sys
sys.stdout.reconfigure(encoding="utf-8")
since = D.datetime.fromisoformat(sys.argv[2] + "T00:00:00+00:00").timestamp()
rows = []
for line in (pathlib.Path(sys.argv[1]) / "runlog" / "gates.log").read_text(encoding="utf-8", errors="replace").splitlines():
    r = dict(f.split("=", 1) for f in line.split("\t") if "=" in f)
    if float(r.get("t", 0)) < since or not r.get("ran", "").isdigit() or int(r["ran"]) < 100 or "started" not in r:
        continue
    wall = float(r["t"]) - D.datetime.fromisoformat(r["started"].replace("Z", "+00:00")).timestamp()
    rows.append((r["started"], wall / 60, r["verdict"], r["run"].split("-")[0]))
walls = sorted(w for _, w, _, _ in rows)
green = [w for _, w, v, _ in rows if v == "GREEN"]
days = (max(D.datetime.fromisoformat(r[0].replace("Z", "+00:00")) for r in rows).timestamp() - since) / 86400
print(f"whole bars {len(rows)} in {days:.1f} days · green {len(green)} · red or other {len(rows) - len(green)}")
print(f"wall, minutes: median {st.median(walls):.0f} · 90th {walls[int(len(walls) * .9)]:.0f} · longest {walls[-1]:.0f}"
      + (f" · green median {st.median(green):.0f}" if green else ""))
print(f"bar hours a day: {sum(walls) / 60 / days:.1f}")
