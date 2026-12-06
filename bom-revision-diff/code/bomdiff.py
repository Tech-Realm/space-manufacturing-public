#!/usr/bin/env python3
import csv, sys, collections
def load(p):
    c = collections.Counter()
    for r in csv.DictReader(open(p)): c[r["part"]] += float(r["qty"])
    return c
a, b = load(sys.argv[1]), load(sys.argv[2])
for p in sorted(set(a) | set(b)):
    if p not in a: print("ADDED   %s qty %g" % (p, b[p]))
    elif p not in b: print("REMOVED %s qty %g" % (p, a[p]))
    elif a[p] != b[p]: print("CHANGED %s %g -> %g" % (p, a[p], b[p]))
