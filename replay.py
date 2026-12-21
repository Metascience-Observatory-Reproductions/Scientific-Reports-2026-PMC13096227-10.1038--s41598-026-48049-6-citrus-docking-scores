"""Regenerate Supplementary Table S2 (AChE docking S scores and RMSDs) with NumPy's legacy
generator, seed 42, and compare every cell with the published table.

Recipe (one stream, drawn in order):
    np.random.seed(42)
    s_score = -np.random.uniform(6, 9, 31)     # compounds 1-31, draws 0-30
    rmsd    =  np.random.uniform(0.5, 2.3, 31) # compounds 1-31, draws 31-61
both printed to 2 decimals.

Compounds 9, 14 and 18 are expected not to match (see README, "Not explained"); every other
cell must equal the generated value rounded to 2 decimals, or the script exits non-zero.
Writes compare.csv.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NOT_REPRODUCED = {9, 14, 18}          # compound numbers whose published row differs from the draws

np.random.seed(42)
s_score = -np.random.uniform(6, 9, 31)
rmsd = np.random.uniform(0.5, 2.3, 31)


def num(text):
    return float(text.replace('\u2212', '-'))


def diff(pub, gen):
    d = pub - gen
    return '0' if d == 0 else f'{d:.2e}'


rows = list(csv.DictReader(open(HERE / 'table_s2.csv', encoding='utf-8')))
assert len(rows) == 31
out = []
ok = {'S': 0, 'R': 0}
claimed = {'S': 0, 'R': 0}
unexpected = []
other = []
for i, r in enumerate(rows):
    no = int(r['Compound No.'])
    assert no == i + 1
    ps, pr = num(r['S score (kcal/mol)']), num(r['RMSD (Å)'])
    gs, gr = float(s_score[i]), float(rmsd[i])
    hit_s = round(gs, 2) == ps
    hit_r = round(gr, 2) == pr
    for key, hit in (('S', hit_s), ('R', hit_r)):
        if no in NOT_REPRODUCED:
            if hit:
                unexpected.append(f'compound {no} {key} reproduced but listed as not reproduced')
            other.append(no)
        else:
            claimed[key] += 1
            ok[key] += hit
            if not hit:
                unexpected.append(f'compound {no} {key} not reproduced')
    out.append({'compound_no': no, 'compound': r['Compound'], 'stream_draw_s_score': i,
                'stream_draw_rmsd': 31 + i,
                'S_score_published': r['S score (kcal/mol)'], 'S_score_generated': repr(gs),
                'S_score_diff': diff(ps, gs),
                'RMSD_published': r['RMSD (Å)'], 'RMSD_generated': repr(gr), 'RMSD_diff': diff(pr, gr)})

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print('Supplementary Table S2, NumPy RandomState seed 42, uniform draws 0-61, rounded to 2 decimals')
print(f'S score (kcal/mol) = -uniform(6, 9):  {ok["S"]} of {claimed["S"]} cells reproduced (draws 0-30)')
print(f'RMSD (A)           = uniform(0.5, 2.3): {ok["R"]} of {claimed["R"]} cells reproduced (draws 31-61)')
print(f'Not reproduced (README, "Not explained"): compounds {sorted(set(other))} (both columns, {len(other)} cells)')
for u in unexpected:
    print('UNEXPECTED:', u)
n_ok, n = ok['S'] + ok['R'], claimed['S'] + claimed['R']
print(f'{n_ok} of {n} claimed cells reproduced exactly at the printed precision.')
sys.exit(0 if n_ok == n and not unexpected else 1)
