#!/usr/bin/env python3
"""Draw the three figures of data paper 1 (court decisions) from data/court-decisions/decisions.csv.

Writes build/data-paper/figures/fig1-region-tier.png, fig2-year.png and fig3-stages.png
(2100 px wide, Puncak green) and prints the numbers quoted in the figure captions.
Rerun at every document refresh: python3 build/data-paper/figures.py
"""
import collections
import csv
import os
import re

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'build', 'data-paper', 'figures')
GREEN, LIGHT, DARK, INK = '#1E6B4A', '#7FBF9A', '#172D24', '#172D24'
plt.rcParams.update({'font.family': ['Inter', 'DejaVu Sans'], 'font.size': 11, 'axes.edgecolor': INK,
                     'axes.labelcolor': INK, 'xtick.color': INK, 'ytick.color': INK, 'text.color': INK,
                     'axes.spines.top': False, 'axes.spines.right': False})

rows = list(csv.DictReader(open(os.path.join(ROOT, 'data', 'court-decisions', 'decisions.csv'), encoding='utf-8')))
N = len(rows)

# Figure 1: region by tier
REG = [('Asia', {'asia'}), ('Africa', {'africa'}), ('Americas', {'latam', 'americas'}), ('Pacific', {'pacific'}),
       ('UN and global', {'intl'}), ('Europe', {'europe'}), ('Middle East', {'mideast', 'gulf'})]
tiers = ['national', 'regional', 'international']
counts = {name: collections.Counter(r['tier'] for r in rows if r['region'] in keys) for name, keys in REG}
order = sorted(counts, key=lambda k: -sum(counts[k].values()))
fig, ax = plt.subplots(figsize=(7, 3.6), dpi=300)
left = [0] * len(order)
for tier, col in zip(tiers, [GREEN, LIGHT, DARK]):
    vals = [counts[k][tier] for k in order]
    ax.barh(order, vals, left=left, color=col, label=tier, edgecolor='white', linewidth=0.4)
    left = [a + b for a, b in zip(left, vals)]
for i, total in enumerate(left):
    ax.text(total + max(left) * 0.008, i, f'{total:,}', va='center')
ax.invert_yaxis()
ax.set_xlabel('Number of decisions')
ax.legend(frameon=False, loc='lower right')
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'fig1-region-tier.png'))
print('Fig. 1 (n = %s): ' % f'{N:,}' + '; '.join(f'{k} {sum(counts[k].values()):,}' for k in order))

# Figure 2: year of decision
years = collections.Counter()
for r in rows:
    m = re.match(r'(\d{4})', r['date'] or '')
    if m:
        years[int(m.group(1))] += 1
fig, ax = plt.subplots(figsize=(7, 3.2), dpi=300)
ax.bar(list(years), list(years.values()), width=0.85, color=GREEN)
ax.set_xlabel('Year of decision')
ax.set_ylabel('Decisions')
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'fig2-year.png'))
print(f'Fig. 2: {min(years)} to {max(years)} (n = {sum(years.values()):,} decisions with a known year)')

# Figure 3: stages, fully coded decisions only
coded = [r for r in rows if r['status'] in ('S', 'P')]
stage = collections.Counter()
for r in coded:
    for s in set(re.findall(r'[1-5]', r['stages'] or '')):
        stage[int(s)] += 1
labels = ['recruitment', 'leaving', 'working abroad', 'changing or losing the job', 'return']
fig, ax = plt.subplots(figsize=(7, 2.8), dpi=300)
vals = [stage[i] for i in range(1, 6)]
ax.barh(labels, vals, color=GREEN)
for i, v in enumerate(vals):
    ax.text(v + max(vals) * 0.01, i, str(v), va='center')
ax.invert_yaxis()
ax.set_xlabel('Fully coded decisions')
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'fig3-stages.png'))
print(f'Fig. 3 (n = {len(coded)}): ' + '; '.join(f'{l} {v}' for l, v in zip(labels, vals)))
