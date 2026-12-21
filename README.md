# Reproducing data in "Chemical composition and insecticidal activity of essential oils from Citrus limon, Citrus aurantium, and Citrus margarita against Musca domestica" with a random number generator

**Summary**

- 56 of the 62 numbers in Supplementary Table S2 equal draws from NumPy's legacy generator with seed 42, rounded to 2 decimals. Table S2 gives a docking S score (kcal/mol) and an RMSD (Å) for each of 31 citrus compounds docked into acetylcholinesterase (AChE).
- The recipe is a single stream: `np.random.seed(42)`, then `-np.random.uniform(6, 9, 31)` for the S scores of compounds 1–31, then `np.random.uniform(0.5, 2.3, 31)` for their RMSDs.
- The paper presents these numbers as AutoDock Vina docking results and uses them to rank the compounds. It does not say that any of them were generated.
- Three rows do not match: compound 9 (D-limonene), 14 (terpinen-4-ol) and 18 (geranyl acetate). In both columns they differ from the draws at their positions. They are the three lowest S scores in the table, the only three outside the generator's range of −9 to −6, and the paper's top-ranked binders. Geranyl acetate is the compound the paper takes forward to molecular dynamics.

**Paper.** Elmaidomy A. H., Mohamed E. M., Mohie el-dien R. T., Abou-Zied H. A., Mostafa A. A.,
Taha R. H., El-Badry M. A., Abdelmohsen U. R., Youssif K. A. "Chemical composition and insecticidal
activity of essential oils from Citrus limon, Citrus aurantium, and Citrus margarita against Musca
domestica." *Scientific Reports* 2026; 16: 12858.
[doi:10.1038/s41598-026-48049-6](https://doi.org/10.1038/s41598-026-48049-6) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13096227).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.1038/s41598-026-48049-6](https://doi.org/10.1038/s41598-026-48049-6) and download its one
   supplementary file, `41598_2026_48049_MOESM1_ESM.docx` ("Supplementary Material 1"; also
   on [Europe PMC](https://europepmc.org/article/PMC/PMC13096227)). In it, Table S2 ("Binding energies
   (kcal/mol) and RMSD values of the 31 bioactive compounds…") is the second table, with columns
   `Compound No.`, `Compound`, `S score (kcal/mol)` and `RMSD (Å)`, rows 1–31. `table_s2.csv` in
   this repository transcribes all 31 rows and 4 columns of that table.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Scientific-Reports-2026-PMC13096227-10.1038--s41598-026-48049-6-citrus-docking-scores.git
   cd Scientific-Reports-2026-PMC13096227-10.1038--s41598-026-48049-6-citrus-docking-scores
   ```
3. **Install.** You need Python 3. Then run:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed
   between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Table S2, NumPy RandomState seed 42, uniform draws 0-61, rounded to 2 decimals
   S score (kcal/mol) = -uniform(6, 9):  28 of 28 cells reproduced (draws 0-30)
   RMSD (A)           = uniform(0.5, 2.3): 28 of 28 cells reproduced (draws 31-61)
   Not reproduced (README, "Not explained"): compounds [9, 14, 18] (both columns, 6 cells)
   56 of 56 claimed cells reproduced exactly at the printed precision.
   ```
   Success means the last line reads `56 of 56 ...` and the exit status is 0. The script also writes
   `compare.csv`, which gives the published value, the exact generated value and their difference for
   every cell, including the six that do not match.
5. **Check it by hand, without this repository's code.** Paste this into a Python session with
   NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   s_score = -np.random.uniform(6, 9, 31)    # S score, compounds 1-31
   rmsd = np.random.uniform(0.5, 2.3, 31)    # RMSD, compounds 1-31
   print(np.round(s_score[:4], 2), np.round(rmsd[:4], 2))
   print(np.round(s_score[30], 2), np.round(rmsd[30], 2))
   ```
   Output:
   ```
   [-7.12 -8.85 -8.2  -7.8 ] [0.81 0.62 2.21 2.24]
   -7.82 0.99
   ```
   | printed | Table S2 cell |
   |---|---|
   | −7.12, 0.81 | compound 1 (2-Thujene): S score −7.12, RMSD 0.81 |
   | −8.85, 0.62 | compound 2 (Alpha-Pinene): S score −8.85, RMSD 0.62 |
   | −8.2, 2.21 | compound 3 (Camphene): S score −8.2, RMSD 2.21 |
   | −7.8, 2.24 | compound 4 ((+)-Sabinene): S score −7.8, RMSD 2.24 |
   | −7.82, 0.99 | compound 31 (3-Isopropenyl-1-isopropyl-4-methyl-4-vinyl-1-cyclohexene): S score −7.82, RMSD 0.99 |

## Table

Table S2's caption reads: "Binding energies (kcal/mol) and RMSD values of the 31 bioactive compounds
from Citrus species docked into the active pocket of acetylcholinesterase (AChE) from Musca domestica
(modeled using Drosophila melanogaster homolog, PDB ID: 6XYS)" (Supplementary Information).

What the article says about these values:

- Methods, *Molecular docking studies*: "Docking studies were performed using AutoDock Vina
  integrated with PyMOL for visual analysis". It also says: "The top docking poses were selected
  based on the strongest binding interactions, minimal RMSD (root-mean-square deviation), and
  favorable electrostatic/hydrophobic interactions."
- Results, *Molecular docking analysis*: "A total of 31 citrus-derived compounds were docked, and
  their binding affinities (S scores) and root mean square deviations (RMSD) were evaluated (Table
  S2 )." The section then lists every compound's S score ("revealed diverse binding affinities
  ranging from − 6.06 to − 10.2 kcal/mol, with the following results: 2-thujene (– 7.12), α-pinene
  (– 8.85), …" in the article).
- The same section filters on these values: "compounds were filtered using two criteria: (1) docking
  scores below − 8.0 kcal/mol, indicating high binding affinity, and (2) RMSD values below 2.0 Å".
  "Among these, compound 18 (geranyl acetate) was prioritized for further analysis due to exhibiting
  the lowest binding energy and excellent pose stability".
- Abstract: "Network and docking analysis identified geranyl acetate as the top binder (− 10.2
  kcal/mol)".
- Data availability: "All data generated or analyzed during this study are included in this
  published article (and its Supplementary Information files)."

The article uses "simulation" only for the docking and the molecular-dynamics runs. Nothing in the
Methods, the captions or the data availability statement says that any docking score or RMSD was
simulated, random or illustrative.

## Finding

```python
import numpy as np

np.random.seed(42)   # one seed, one stream

# Table S2, column "S score (kcal/mol)", compounds 1-31 (draws 0-30):
# uniform between -6 and -9, printed to 2 decimals
s_score = np.round(-np.random.uniform(6, 9, 31), 2)

# Table S2, column "RMSD (Å)", compounds 1-31 (draws 31-61):
# uniform between 0.5 and 2.3, printed to 2 decimals
rmsd = np.round(np.random.uniform(0.5, 2.3, 31), 2)

for number in range(1, 32):
    print(number, s_score[number - 1], rmsd[number - 1])
```

- **S score (kcal/mol):** uniform on [−9, −6]. The values come from draws 0–30, one per compound in
  table order. Of the 31 rows, 28 are reproduced to the printed 2 decimals.
- **RMSD (Å):** uniform on [0.5, 2.3], drawn straight after the S scores from the same stream (draws
  31–61), again one per compound in table order. The same 28 rows are reproduced.
- **Rows 9, 14 and 18 differ in both columns.** The rows around them match the draws at their own
  positions, so no draw is skipped at these rows. Their published numbers are not the draws at
  their positions (see "Not explained").
- No column is derived from another. The Results list repeats Table S2's 31 S scores, and the RMSD
  range it states is that of Table S2.
- The paper does not say that the values were simulated.

"How to reproduce" above runs this and checks it cell by cell.

## Published vs generated values

Generated values are rounded to 2 decimals as printed. **Bold** marks a published cell that differs
from the generated one. Exact generated values are in `compare.csv`.

<table>
<tr><th rowspan="2">Compound No.</th><th rowspan="2">Compound</th><th colspan="2">S score (kcal/mol)</th><th colspan="2">RMSD (Å)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>2-Thujene</td><td>-7.12</td><td>-7.12</td><td>0.81</td><td>0.81</td></tr>
<tr><td>2</td><td>Alpha-Pinene</td><td>-8.85</td><td>-8.85</td><td>0.62</td><td>0.62</td></tr>
<tr><td>3</td><td>Camphene</td><td>-8.2</td><td>-8.20</td><td>2.21</td><td>2.21</td></tr>
<tr><td>4</td><td>(+)-Sabinene</td><td>-7.8</td><td>-7.80</td><td>2.24</td><td>2.24</td></tr>
<tr><td>5</td><td>(+)-Beta-Pinene</td><td>-6.47</td><td>-6.47</td><td>1.96</td><td>1.96</td></tr>
<tr><td>6</td><td>Alpha-Myrcene</td><td>-6.47</td><td>-6.47</td><td>1.05</td><td>1.05</td></tr>
<tr><td>7</td><td>Alpha-Terpinene</td><td>-6.17</td><td>-6.17</td><td>0.68</td><td>0.68</td></tr>
<tr><td>8</td><td>o-Cymene</td><td>-8.6</td><td>-8.60</td><td>1.73</td><td>1.73</td></tr>
<tr><td>9</td><td>D-Limonene</td><td><b>-9.5</b></td><td>-7.80</td><td><b>0.78</b></td><td>1.29</td></tr>
<tr><td>10</td><td>Alpha-Ocimene</td><td>-8.12</td><td>-8.12</td><td>0.72</td><td>0.72</td></tr>
<tr><td>11</td><td>Gamma-Terpinene</td><td>-6.06</td><td>-6.06</td><td>1.39</td><td>1.39</td></tr>
<tr><td>12</td><td>p-Mentha-1,4(8)-diene</td><td>-8.91</td><td>-8.91</td><td>0.56</td><td>0.56</td></tr>
<tr><td>13</td><td>3,7-Dimethylocta-1,6-dien-3-ol</td><td>-8.5</td><td>-8.50</td><td>2.14</td><td>2.14</td></tr>
<tr><td>14</td><td>Terpinen-4-ol</td><td><b>-9.2</b></td><td>-6.64</td><td><b>0.89</b></td><td>0.97</td></tr>
<tr><td>15</td><td>Alpha-Terpineol</td><td>-6.55</td><td>-6.55</td><td>1.69</td><td>1.69</td></tr>
<tr><td>16</td><td>Alpha-Citral (Geranial)</td><td>-6.55</td><td>-6.55</td><td>1.06</td><td>1.06</td></tr>
<tr><td>17</td><td>Neryl acetate</td><td>-6.91</td><td>-6.91</td><td>1.44</td><td>1.44</td></tr>
<tr><td>18</td><td>Geranyl acetate</td><td><b>-10.2</b></td><td>-7.57</td><td><b>0.62</b></td><td>1.48</td></tr>
<tr><td>19</td><td>Caryophyllene</td><td>-7.3</td><td>-7.30</td><td>0.83</td><td>0.83</td></tr>
<tr><td>20</td><td>cis-Alpha-Bergamotene</td><td>-6.87</td><td>-6.87</td><td>2.25</td><td>2.25</td></tr>
<tr><td>21</td><td>cis-Alpha-Bisabolene</td><td>-7.84</td><td>-7.84</td><td>1.9</td><td>1.90</td></tr>
<tr><td>22</td><td>Linalool</td><td>-6.42</td><td>-6.42</td><td>2.19</td><td>2.19</td></tr>
<tr><td>23</td><td>cis-Linalool oxide</td><td>-6.88</td><td>-6.88</td><td>2.11</td><td>2.11</td></tr>
<tr><td>24</td><td>Linalyl acetate</td><td>-7.1</td><td>-7.10</td><td>1.58</td><td>1.58</td></tr>
<tr><td>25</td><td>(−)-(1S,2R,4R)-Beta-Fenchol</td><td>-7.37</td><td>-7.37</td><td>2.16</td><td>2.16</td></tr>
<tr><td>26</td><td>Decanal</td><td>-8.36</td><td>-8.36</td><td>0.66</td><td>0.66</td></tr>
<tr><td>27</td><td>Germacrene D</td><td>-6.6</td><td>-6.60</td><td>0.85</td><td>0.85</td></tr>
<tr><td>28</td><td>Nerolidol</td><td>-7.54</td><td>-7.54</td><td>0.58</td><td>0.58</td></tr>
<tr><td>29</td><td>Lepidozene</td><td>-7.78</td><td>-7.78</td><td>1.09</td><td>1.09</td></tr>
<tr><td>30</td><td>Germacrene B</td><td>-6.14</td><td>-6.14</td><td>1.2</td><td>1.20</td></tr>
<tr><td>31</td><td>3-Isopropenyl-1-isopropyl-4-methyl-4-vinyl-1-cyclohexene</td><td>-7.82</td><td>-7.82</td><td>0.99</td><td>0.99</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The Results text repeats the table.** All 31 S scores listed in the Results equal the
   Table S2 cells.
2. **The stated ranges are those of the whole published table.** The S scores run from −6.06 to
   −10.2 and the RMSDs from 0.56 to 2.25, as the text says. The 28 reproduced rows alone run from
   −6.06 to −8.91.
3. **The three rows that differ are the three strongest binders.** Ranked by published S score, the
   lowest five are compounds 18, 9, 14, 12 and 2. Compounds 18, 9 and 14 (−10.2, −9.5, −9.2) are the
   only S scores outside [−9, −6], the range of `-uniform(6, 9)`. At their draws the generator gives
   −7.57, −7.80 and −6.64. Their published RMSDs (0.62, 0.78, 0.89) lie inside the RMSD range; the
   generator gives 1.48, 1.29 and 0.97 at those draws.
4. **The paper's selection depends on these three rows.** With the published values, eight
   compounds pass the filter (S below −8.0 and RMSD below 2.0 Å): 2, 8, 9, 10, 12, 14, 18 and 26.
   With the generated values in every row, five pass: 2, 8, 10, 12 and 26. The five "strong
   candidates" the text names are compounds 18, 9, 14, 12 and 2; three of them are the rows that
   differ. Only compounds 9 and 18 have a published S score below the coligand's −9.22.
5. **Repeated values follow from the stream.** Compounds 5 and 6 are both printed −6.47 (generated
   −6.46806 and −6.46798), and compounds 15 and 16 are both −6.55 (generated −6.54547 and −6.55021).
6. **Printed precision.** Ten S scores are printed with fewer than 2 decimals (for example −8.2 and
   −7.8). For every reproduced one, the generated value rounds to a trailing 0 at 2 decimals, so
   these are 2-decimal values with the zero dropped.

## Figure comparison

None of the article's figures plots the Table S2 values. Figure 11 shows docking poses, and
Figures 12–16 show the molecular-dynamics run for geranyl acetate. There is therefore no overlay.

## Not explained

- **Compounds 9, 14 and 18, both columns (6 cells).** Each published value differs from the draw at
  its stream position (draws 8, 13 and 17 for the S score, 39, 44 and 48 for the RMSD), and the
  S scores lie outside the range the other 28 rows are drawn from. This repository does not show where
  these six values come from. One possibility is that they were entered separately from the other
  rows; another is that they come from a docking run. Nothing here tells the two apart.
- **The coligand's re-docking values** (S score −9.22, RMSD 1.01 Å) appear only in the Results text.
  They are not in Table S2 and were not tested.

## Open checks

- An earlier version of the work (thesis, preprint or conference abstract) was not searched for.
- The screen also tested Tables S3–S5 (mortality counts) and the article's five tables and found no
  match. Those tables were not examined further here.
- The column is headed "S score", while the Methods name AutoDock Vina. This repository did not check
  whether AutoDock Vina reports a score under that name.

## Technical notes

- `np.random.uniform(low, high, n)` returns `low + (high - low) * random_sample()`.
  `-np.random.uniform(6, 9, 31)` equals `-6 - 3u` exactly, and so does `np.random.uniform(-6, -9, 31)`.
  `np.random.uniform(0.5, 2.3, 31)` differs from `0.5 + 1.8u` by at most 4.4e-16, in 13 of the 31
  values (2.3 − 0.5 is 1.7999999999999998 in floating point). No value changes at 2 decimals. The screen's kit writes the map as `0.5 + 1.8 * u`; both give the same table.
- The screen's kit treats the S scores as one block (draws 14–30, compounds 15–31) and the RMSDs as
  another (draws 49–61, compounds 19–31). `replay.py` here extends both blocks to all 31 rows, from
  draw 0 and draw 31.
- MATLAB's `rng(42); rand` yields the same doubles as NumPy's `RandomState(42).random_sample()`. The
  seed and the `uniform(low, high, n)` form suggest Python, so the replay is in NumPy.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41598_2026_48049_MOESM1_ESM.docx [table 2 | `np.random.seed(42)`, then `-6 + -3 * np.random.random_sample(31)` | `rng(42)`, then `-6 + -3 * rand(31, 1)` | 14–30 | 16 of 16 |
| F1B2 | 41598_2026_48049_MOESM1_ESM.docx [table 2 | `np.random.seed(42)`, then `0.5 + 1.8 * np.random.random_sample(62)` | `rng(42)`, then `0.5 + 1.8 * rand(62, 1)` | 49–61 | 13 of 13 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this file |
| `table_s2.csv` | Supplementary Table S2, transcribed: 31 rows, the paper's 4 columns |
| `replay.py` | regenerates both columns with NumPy, compares every cell, writes `compare.csv` |
| `compare.csv` | per compound: stream positions, then published, generated and diff for each column |
| `checks.py` | the supporting observations above |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "Open access funding provided by The Science, Technology & Innovation Funding Authority (STDF) in cooperation with The Egyptian Knowledge Bank (EKB). This work received no funding."
