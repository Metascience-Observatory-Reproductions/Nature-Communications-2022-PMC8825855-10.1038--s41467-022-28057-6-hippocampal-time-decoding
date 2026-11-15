"""Regenerate the last nine rows of two columns of Supplementary Fig. 7c (Nature Communications 2022,
DOI 10.1038/s41467-022-28057-6) from NumPy's legacy Mersenne Twister seeded with 5489.

    rs = np.random.RandomState(5489); u = rs.random_sample(148)
    Odd/Even, sheet rows 48-56 : lo_oddeven + B_ODDEVEN * u[130:139]
    Halves,   sheet rows 48-56 : lo_halves  + B_HALVES  * u[139:148]

lo_* is the smallest value of the column among rows 3-47 (the rows that are not regenerated).
B_* are the scale constants fitted from the nine published values of each column.

Writes compare.csv; exits non-zero unless every one of the 18 cells equals its generated value
(|published - generated| <= TOL).
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TOL = 1e-12
B_HALVES = 0.08289525208989175     # fitted from the nine published Halves values
B_ODDEVEN = 0.0535659413034479     # fitted from the nine published Odd/Even values
FIRST, LAST = 48, 56               # sheet rows regenerated (9 rows)
REPLAY = {'Halves': (139, B_HALVES), 'Odd/Even': (130, B_ODDEVEN)}   # stream position of first draw, scale

rows = {int(r['sheet_row']): r for r in csv.DictReader(open(HERE / 'Suppl_Fig_7c_Reconstructed_time_accuracy.csv', encoding='utf-8'))}
u = np.random.RandomState(5489).random_sample(148)   # same numbers as MATLAB rng('default'); rand

out = [{'sheet_row': str(r), **{f'stream_pos_{c}': str(REPLAY[c][0] + r - FIRST) for c in REPLAY}} for r in range(FIRST, LAST + 1)]
n_ok = n = 0
for col, (pos, b) in REPLAY.items():
    lo = min(float(rows[r][col]) for r in range(3, FIRST))       # smallest value of rows 3-47
    gen = lo + b * u[pos:pos + (LAST - FIRST + 1)]
    for o, g in zip(out, gen):
        pub = float(rows[int(o['sheet_row'])][col])
        d = pub - float(g)
        o[f'{col}_published'] = repr(pub)
        o[f'{col}_generated'] = repr(float(g))
        o[f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
        n += 1
        n_ok += abs(d) <= TOL
    print(f'{col}: lo = {lo!r}, b = {b!r}; max |published - generated| = '
          f'{max(abs(float(o[col + "_published"]) - float(o[col + "_generated"])) for o in out):.2e}')

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, ['sheet_row', 'stream_pos_Halves', 'stream_pos_Odd/Even'] +
                       [f'{c}_{k}' for c in REPLAY for k in ('published', 'generated', 'diff')])
    w.writeheader()
    w.writerows(out)
print(f'\n{n_ok} of {n} published cells reproduced (tolerance {TOL:g}).')
sys.exit(0 if n_ok == n else 1)
