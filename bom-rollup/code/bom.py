#!/usr/bin/env python3
# Explode a multi-level BOM into a flat, costed list.
import csv, sys, argparse, collections
ap = argparse.ArgumentParser(); ap.add_argument("assembly"); ap.add_argument("parts"); ap.add_argument("top")
ap.add_argument("--units", type=float, default=1); a = ap.parse_args()
tree = collections.defaultdict(list)
for r in csv.DictReader(open(a.assembly)):
    tree[r["parent"]].append((r["child"], float(r["qty"])))
parts = {r["part"]: r for r in csv.DictReader(open(a.parts))}
tot = collections.Counter()
def walk(p, mult, path):
    if p in path: sys.exit("cycle: " + " > ".join(path + [p]))
    if p not in tree: tot[p] += mult; return
    for c, q in tree[p]: walk(c, mult * q, path + [p])
walk(a.top, a.units, [])
w = csv.writer(sys.stdout); w.writerow(["part", "description", "qty", "unit_cost", "extended"])
grand = 0.0
for p in sorted(tot):
    info = parts.get(p, {}); uc = info.get("unit_cost", "")
    ext = round(tot[p] * float(uc), 2) if uc else ""
    if ext != "": grand += ext
    w.writerow([p, info.get("description", "MISSING-IN-PARTS-MASTER"), tot[p], uc, ext])
w.writerow(["TOTAL", "", "", "", round(grand, 2)])
