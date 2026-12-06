#!/usr/bin/env python3
import csv, math, argparse
ap = argparse.ArgumentParser(); ap.add_argument("chain"); ap.add_argument("--min", type=float); ap.add_argument("--max", type=float); a = ap.parse_args()
rows = list(csv.DictReader(open(a.chain)))
nom = sum(float(r["nominal"]) * int(r["direction"]) for r in rows)
wc = sum(abs(float(r["tol"])) for r in rows); rss = math.sqrt(sum(float(r["tol"]) ** 2 for r in rows))
print("nominal=%.4f worst_case=+-%.4f (%.4f..%.4f) rss=+-%.4f (%.4f..%.4f)" % (nom, wc, nom - wc, nom + wc, rss, nom - rss, nom + rss))
if a.min is not None:
    print("worst_case:", "PASS" if nom - wc >= a.min and nom + wc <= a.max else "FAIL")
    print("rss:", "PASS" if nom - rss >= a.min and nom + rss <= a.max else "FAIL")
