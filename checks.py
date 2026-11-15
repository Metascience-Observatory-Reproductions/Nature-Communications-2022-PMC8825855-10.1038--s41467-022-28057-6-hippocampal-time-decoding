"""Consistency checks on Supplementary Fig. 7c that need no generator beyond the seed-5489 stream scan in (2)-(3)."""
import csv
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as sw

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'Suppl_Fig_7c_Reconstructed_time_accuracy.csv', encoding='utf-8')))
NAMES = ['Halves', 'Quarters', 'Odd/Even', 'Leave-one-out']
col = {n: np.array([float(r[n]) for r in rows if r[n] != ''], float) for n in NAMES}
srow = {n: np.array([int(r['sheet_row']) for r in rows if r[n] != '']) for n in NAMES}
stream = np.random.RandomState(5489).random_sample(6000)
POS = {'Halves': 139, 'Odd/Even': 130}

print('1. Column lengths (values per column; sheet rows)')
for n in NAMES:
    print(f'   {n:14s} n = {len(col[n])}, sheet rows {srow[n][0]}-{srow[n][-1]}, min {col[n].min():.6g}, max {col[n].max():.6g}')
print('   Supplementary Fig. 7 legend (supplementary PDF): halves n=54, quarters n=50, odd/even n=54, leave-one-out n=55 trials')

print('\n2. Exact affine fit of the last nine rows (48-56) to the stream, intercept and slope both free')
for n, p in POS.items():
    y = col[n][-9:]
    A = np.vstack([np.ones(9), stream[p:p + 9]]).T
    (a, b), *_ = np.linalg.lstsq(A, y, rcond=None)
    res = np.abs(A @ [a, b] - y).max()
    lo = col[n][:-9].min()
    print(f'   {n:9s} stream {p}-{p+8}: a = {float(a)!r}, b = {float(b)!r}, max residual {res:.1e}; '
          f'smallest value in rows 3-47 = {float(lo)!r} (a - that = {a - lo:.1e}); a + b = {a + b:.10f}')
    inside = int(((col[n][:-9] >= a) & (col[n][:-9] < a + b)).sum())
    print(f'             {inside} of {len(col[n]) - 9} other values lie inside [a, a + b); the nine generated rows have '
          f'mean {y.mean():.4f}, rows 3-47 mean {col[n][:-9].mean():.4f}')

print('\n3. Same nine rows against every start position in the first 6000 draws of the stream (relative misfit = residual / sd of the rows)')
for n, p in POS.items():
    y = col[n][-9:]
    S = sw(stream, 9)
    Sc = S - S.mean(1, keepdims=True)
    yc = y - y.mean()
    slope = Sc @ yc / (Sc ** 2).sum(1)
    resid = np.sqrt(((yc[None, :] - slope[:, None] * Sc) ** 2).sum(1)) / np.sqrt((yc ** 2).sum())
    order = np.argsort(resid)
    print(f'   {n:9s} best start {order[0]} (misfit {resid[order[0]]:.1e}); next best start {order[1]} (misfit {resid[order[1]]:.3f})')

print('\n4. Any other 6-row window of any column that is an affine function of 6 consecutive draws (first 6000 draws, correlation > 1 - 1e-8)')
found = []
W = 6
S = sw(stream, W)
Sc = S - S.mean(1, keepdims=True)
Sn = np.linalg.norm(Sc, axis=1)
for n in NAMES:
    y = col[n]
    for j in range(len(y) - W + 1):
        yc = y[j:j + W] - y[j:j + W].mean()
        r = Sc @ yc / Sn / np.linalg.norm(yc)
        for k in np.where(np.abs(r) > 1 - 1e-8)[0]:
            found.append((n, int(srow[n][j]), int(k)))
for n in NAMES:
    w = [f for f in found if f[0] == n]
    print(f'   {n:14s} windows found: {len(w)}' + (f' (first rows {w[0][1]}-{w[-1][1] + W - 1}, stream starts {w[0][2]}-{w[-1][2]})' if w else ''))
print('   (the windows found are all inside the nine rows of check 2; the rest of the table gives none)')

print('\n5. Trial counts in the paper (Results, Fig. 2e): per-subject t(df) = 11, 6, 13, 11, 9, i.e. 12, 7, 14, 12, 10 sequences')
sizes = [12, 7, 14, 12, 10]
print(f'   sum = {sum(sizes)} (the Leave-one-out column has {len(col["Leave-one-out"])} values); first four subjects = {sum(sizes[:4])}; '
      f'Halves and Odd/Even have {len(col["Halves"])}, i.e. {len(col["Halves"]) - sum(sizes[:4])} rows after the first four subjects')
print('   (the sheet has no subject labels, so this is only a count; Fig. 2e is a different panel from Suppl. Fig. 7)')

print('\n6. Column summaries, rows 3-47 / rows 48-56 (mean, SD)')
for n in POS:
    a, b = col[n][:-9], col[n][-9:]
    print(f'   {n:9s} rows 3-47: {a.mean():.4f}, {a.std(ddof=1):.4f}; rows 48-56: {b.mean():.4f}, {b.std(ddof=1):.4f}; whole column {col[n].mean():.4f} +- SEM {col[n].std(ddof=1) / np.sqrt(len(col[n])):.4f}')

print('\n7. Is the scale b (or a + b) a simple statistic of the other rows? (range, sd, mean, max, max - min of every run of >= 2 consecutive rows 3-47)')
hits = 0
for n, p in POS.items():
    y = col[n][-9:]
    A = np.vstack([np.ones(9), stream[p:p + 9]]).T
    (a, b), *_ = np.linalg.lstsq(A, y, rcond=None)
    c = col[n][:-9]
    tested = 0
    for i in range(len(c)):
        for j in range(i + 2, len(c) + 1):
            s = c[i:j]
            for v in (s.max() - s.min(), s.std(ddof=1), s.mean(), s.max(), s.max() - c.min()):
                tested += 1
                if abs(v - b) < 1e-6 or abs(v - (a + b)) < 1e-6:
                    hits += 1
                    print(f'   {n}: rows {i + 3}-{j + 2} gives {v!r}')
    print(f'   {n:9s}: {tested} statistics tested against b = {float(b):.6f} and a + b = {float(a + b):.6f} (tolerance 1e-6)')
print(f'   matches: {hits}')
