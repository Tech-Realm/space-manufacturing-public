#!/usr/bin/env python3
import csv, argparse
ap = argparse.ArgumentParser(); ap.add_argument("cutlist"); ap.add_argument("--sheet", default="1220x2440")
ap.add_argument("--kerf", type=float, default=3); ap.add_argument("--no-rotate", action="store_true"); a = ap.parse_args()
SW, SH = map(float, a.sheet.split("x")); k = a.kerf
items = []
for r in csv.DictReader(open(a.cutlist)):
    w, h = float(r["w"]), float(r["h"])
    if not a.no_rotate and w > h: w, h = h, w
    items += [(r["part"], w, h)] * int(r["qty"])
items.sort(key=lambda t: -t[2])
sheets = []  # each: list of shelves [y, height, used_w]
place = []
for name, w, h in items:
    if (w > SW or h > SH) and (a.no_rotate or h > SW or w > SH): print("TOO-BIG", name); continue
    done = False
    for si, shelves in enumerate(sheets):
        for sh in shelves:
            if h <= sh[1] and sh[2] + w <= SW: sh[2] += w + k; place.append((si, name)); done = True; break
        if done: break
        top = sum(s[1] + k for s in shelves)
        if top + h <= SH and w <= SW: shelves.append([top, h, w + k]); place.append((si, name)); done = True; break
    if not done: sheets.append([[0, h, w + k]]); place.append((len(sheets) - 1, name))
area = sum(w * h for _, w, h in items)
print("sheets=%d yield=%.1f%%" % (len(sheets), 100 * area / (len(sheets) * SW * SH) if sheets else 0))
