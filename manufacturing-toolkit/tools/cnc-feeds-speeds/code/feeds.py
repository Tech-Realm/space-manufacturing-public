#!/usr/bin/env python3
import argparse, math
ap = argparse.ArgumentParser()
for k in ("vc", "d", "fz"): ap.add_argument("--" + k, type=float, required=True)
ap.add_argument("--z", type=int, required=True); ap.add_argument("--max-rpm", type=float, default=1e9); a = ap.parse_args()
rpm = 1000 * a.vc / (math.pi * a.d); capped = rpm > a.max_rpm; rpm = min(rpm, a.max_rpm)
feed = rpm * a.z * a.fz
print("rpm=%d feed_mm_min=%d%s" % (round(rpm), round(feed), " (rpm capped by machine)" if capped else ""))
