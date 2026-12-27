"""Builds the three figures from data/. Run from repo root."""
import csv, pathlib, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = pathlib.Path(__file__).resolve().parent.parent
plt.rcParams.update({'figure.facecolor': '#060e18', 'axes.facecolor': '#060e18', 'text.color': '#e6edf3', 'axes.labelcolor': '#9aa7b4',
                     'xtick.color': '#9aa7b4', 'ytick.color': '#9aa7b4', 'axes.edgecolor': '#2b3a4a', 'font.family': 'monospace', 'font.size': 11})
CY, GOLD, RED = '#59d9ff', '#ffcc4d', '#ff6157'
ph = list(csv.DictReader(open(R / 'data/phases.csv'))); rt = list(csv.DictReader(open(R / 'data/routes.csv'))); sp = list(csv.DictReader(open(R / 'data/speed.csv')))
# 1 scores
fig, ax = plt.subplots(figsize=(10, 4.2))
names = [p['phase'] for p in ph]; sc = [int(p['score']) for p in ph]
cols = [CY if p['driver_took_safest'] == 'true' else GOLD for p in ph]
ax.bar(names, sc, color=cols); ax.set_ylim(0, 100); ax.set_ylabel('phase score')
for i, v in enumerate(sc): ax.text(i, v + 2, str(v), ha='center', color='#e6edf3')
ax.set_title('Score by phase · cyan = safest route taken, gold = not', loc='left', color='#e6edf3')
plt.xticks(rotation=20); fig.tight_layout(); fig.savefig(R / 'figures/01-scores.png', dpi=130); plt.close(fig)
# 2 routes
phases = [p['phase'] for p in ph if any(r['phase'] == p['phase'] for r in rt)]
fig, ax = plt.subplots(figsize=(10, 4.8))
for i, phs in enumerate(phases):
    rs = [r for r in rt if r['phase'] == phs]
    for j, r in enumerate(rs):
        v = int(r['danger_pct']); c = CY if v < 30 else GOLD if v < 60 else RED
        ax.bar(i + (j - 1) * 0.27, v, 0.25, color=c, edgecolor='white' if r['driver'] == '1' else 'none', linewidth=2)
ax.set_xticks(range(len(phases))); ax.set_xticklabels(phases, rotation=20); ax.set_ylabel('route danger (%)')
ax.set_title('Three routes per phase · white outline = the one he took', loc='left', color='#e6edf3')
fig.tight_layout(); fig.savefig(R / 'figures/02-routes.png', dpi=130); plt.close(fig)
# 3 speed
fig, ax = plt.subplots(figsize=(10, 3.8))
ax.plot([float(x['t_s']) for x in sp], [int(x['speed_kmh']) for x in sp], color=CY, lw=2, marker='o', ms=4)
for p in ph: ax.axvline(float(p['t_start_s']), color='#2b3a4a', lw=1); ax.text(float(p['t_start_s']) + 0.2, 305, p['phase'], fontsize=8, color='#9aa7b4', rotation=90, va='top')
ax.set_ylim(0, 310); ax.set_xlabel('time in film (s)'); ax.set_ylabel('km/h')
ax.set_title('Speed read off the steering-wheel display', loc='left', color='#e6edf3')
fig.tight_layout(); fig.savefig(R / 'figures/03-speed.png', dpi=130); print('ok')
