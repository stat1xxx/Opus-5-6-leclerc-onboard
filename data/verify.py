"""Checks the phase table against the route snapshots and recomputes the headline numbers."""
import csv, pathlib
d = pathlib.Path(__file__).resolve().parent
ph = list(csv.DictReader(open(d / 'phases.csv'))); rt = list(csv.DictReader(open(d / 'routes.csv')))
for p in ph:
    r = [x for x in rt if x['phase'] == p['phase']]
    if not r: continue
    drv = [x for x in r if x['driver'] == '1'][0]; best = min(r, key=lambda x: int(x['danger_pct']))
    assert (drv['route'] == best['route']) == (p['driver_took_safest'] == 'true'), p['phase']
scores = [int(p['score']) for p in ph]
print(f"phases: {len(ph)}")
print(f"safest route taken: {sum(p['driver_took_safest'] == 'true' for p in ph)} of {len(ph)}")
print(f"drive score (mean of phases): {sum(scores) / len(scores):.1f} -> shown as 87")
print(f"worst phase: {min(ph, key=lambda p: int(p['score']))['phase']} ({min(scores)})")
print(f"top speed: {max(int(x['speed_kmh']) for x in csv.DictReader(open(d / 'speed.csv')))} km/h")
