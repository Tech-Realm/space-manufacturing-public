#!/usr/bin/env python3
import re, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument("file"); ap.add_argument("--x", type=float, default=300)
ap.add_argument("--y", type=float, default=300); ap.add_argument("--z", type=float, default=80); ap.add_argument("--max-feed", type=float, default=3000)
a = ap.parse_args()
pos = {"X": 0.0, "Y": 0.0, "Z": 0.0}; absolute = True; units = None; spindle = False; feed = 0.0; fails = []
for n, raw in enumerate(open(a.file), 1):
    line = re.sub(r"\(.*?\)|;.*", "", raw).upper().strip()
    if not line: continue
    words = dict((m[0], float(m[1:])) for m in re.findall(r"[A-Z][-+]?\d*\.?\d+", line))
    codes = re.findall(r"([GM])(\d+)", line)
    for k, v in codes:
        c = k + str(int(v))
        if c == "G20": units = "inch"
        if c == "G21": units = "mm"
        if c == "G90": absolute = True
        if c == "G91": absolute = False
        if c in ("M3", "M4"): spindle = True
        if c == "M5": spindle = False
    if "F" in words:
        feed = words["F"]
        if feed > a.max_feed: fails.append("line %d: feed %g > max %g" % (n, feed, a.max_feed))
    moved = False
    for ax in "XYZ":
        if ax in words:
            pos[ax] = words[ax] if absolute else pos[ax] + words[ax]; moved = True
    gs = [k + str(int(v)) for k, v in codes if k == "G"]
    if moved and any(g in ("G1", "G2", "G3") for g in gs) and not spindle and pos["Z"] < 0:
        fails.append("line %d: cutting move below Z0 with spindle off" % n)
    if pos["X"] < 0 or pos["X"] > a.x or pos["Y"] < 0 or pos["Y"] > a.y or pos["Z"] > a.z or pos["Z"] < -a.z:
        fails.append("line %d: position %s outside envelope" % (n, pos))
if units is None: fails.insert(0, "no G20/G21 units set")
print("FAIL" if fails else "PASS"); [print(" -", f) for f in fails]
sys.exit(1 if fails else 0)
