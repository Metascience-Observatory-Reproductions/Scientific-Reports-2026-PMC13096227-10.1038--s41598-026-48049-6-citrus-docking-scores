"""Consistency checks on Supplementary Table S2 that need no generator code beyond the recipe's
ranges, plus a comparison with the docking results quoted in the article's Results section.

Reads table_s2.csv (transcribed from the supplementary docx) and compare.csv (written by
replay.py: run that first).
"""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def num(text):
    return float(text.replace('\u2212', '-'))


tab = list(csv.DictReader(open(HERE / 'table_s2.csv', encoding='utf-8')))
cmp_ = list(csv.DictReader(open(HERE / 'compare.csv', encoding='utf-8')))
no = [int(r['Compound No.']) for r in tab]
name = {int(r['Compound No.']): r['Compound'] for r in tab}
S = {int(r['Compound No.']): num(r['S score (kcal/mol)']) for r in tab}
R = {int(r['Compound No.']): num(r['RMSD (Å)']) for r in tab}
GS = {int(r['compound_no']): round(float(r['S_score_generated']), 2) for r in cmp_}
GR = {int(r['compound_no']): round(float(r['RMSD_generated']), 2) for r in cmp_}
diff_rows = [k for k in no if S[k] != GS[k] or R[k] != GR[k]]
same_rows = [k for k in no if k not in diff_rows]

# S scores listed one by one in the Results ("Molecular docking analysis"), in compound order:
# "2-thujene (- 7.12), alpha-pinene (- 8.85), camphene (- 8.2), ..., 3-isopropenyl-...-cyclohexene (- 7.82)"
RESULTS_TEXT_S = [-7.12, -8.85, -8.2, -7.8, -6.47, -6.47, -6.17, -8.6, -9.5, -8.12, -6.06, -8.91,
                  -8.5, -9.2, -6.55, -6.55, -6.91, -10.2, -7.3, -6.87, -7.84, -6.42, -6.88, -7.1,
                  -7.37, -8.36, -6.6, -7.54, -7.78, -6.14, -7.82]

print('1. The Results text repeats every S score of Table S2.')
same_text = sum(RESULTS_TEXT_S[k - 1] == S[k] for k in no)
print(f'   {same_text} of 31 S scores quoted in the Results equal the Table S2 cell.')

print('2. The ranges the Results state are the ranges of the whole published table.')
print(f'   S score: min {min(S.values())}, max {max(S.values())} '
      '(text: "ranging from - 6.06 to - 10.2 kcal/mol")')
print(f'   RMSD:    min {min(R.values())}, max {max(R.values())} '
      '(text: "rmsd values ranged between 0.56 and 2.25")')
s28 = [S[k] for k in same_rows]
print(f'   The {len(same_rows)} reproduced rows alone: S score {max(s28)} to {min(s28)}.')

print('3. The rows that differ from the draws are the three strongest binders.')
print(f'   Rows whose published values differ from the generated ones: {diff_rows}')
for k in diff_rows:
    print(f'   {k:2d} {name[k]:<18s} published S {S[k]:6.2f}, RMSD {R[k]:.2f} | '
          f'generated at its draws: S {GS[k]:6.2f}, RMSD {GR[k]:.2f}')
rank = sorted(no, key=lambda k: S[k])
print(f'   Compounds ranked by published S score, lowest first: {rank[:5]}')
out_s = [k for k in no if not (-9 <= S[k] <= -6)]
out_r = [k for k in no if not (0.5 <= R[k] <= 2.3)]
print(f'   S scores outside [-9, -6], the range of -uniform(6, 9): compounds {out_s}')
print(f'   RMSDs outside [0.5, 2.3], the range of uniform(0.5, 2.3): compounds {out_r}')

print('4. The Results filter (S below -8.0 and RMSD below 2.0 A).')
passed = [k for k in no if S[k] < -8.0 and R[k] < 2.0]
passed_gen = [k for k in no if GS[k] < -8.0 and GR[k] < 2.0]
print(f'   Published table: {len(passed)} compounds pass: {passed}')
print(f'   Generated values in every row: {len(passed_gen)} pass: {passed_gen}')
named = [18, 9, 14, 12, 2]   # "geranyl acetate ..., D-limonene ..., terpinen-4-ol ..., p-mentha-1,4(8)-diene ..., and alpha-pinene"
print(f'   The five compounds the text names as "strong candidates": {named}; '
      f'{sum(k in diff_rows for k in named)} of them are rows that differ from the draws.')
better = [k for k in no if S[k] < -9.22]
print(f'   Compounds with a published S score below the coligand\'s -9.22: {better}')

print('5. Repeated values in the table follow from the stream.')
for a, b in [(5, 6), (15, 16)]:
    ga = float(next(r['S_score_generated'] for r in cmp_ if int(r['compound_no']) == a))
    gb = float(next(r['S_score_generated'] for r in cmp_ if int(r['compound_no']) == b))
    print(f'   compounds {a} and {b}: both printed {S[a]}; generated {ga:.5f} and {gb:.5f}')

print('6. Printed precision.')
one_dp = [k for k in no if len(tab[k - 1]['S score (kcal/mol)'].split('.')[-1]) < 2]
print(f'   S scores printed with fewer than 2 decimals: compounds {one_dp}; '
      'for the reproduced ones the generated value rounds to a trailing 0 at 2 decimals '
      f'({all(GS[k] == S[k] for k in one_dp if k in same_rows)}).')
