# Reproducing data in "Hippocampal ensembles represent sequential relationships among an extended sequence of nonspatial events" with a random number generator

**Summary**

- The last nine rows (sheet rows 48-56) of the `Halves` column and the last nine rows of the `Odd/Even` column of Supplementary Fig. 7c ("Reconstructed time accuracy") are reproduced: 18 of 18 cells equal the output of a seeded uniform generator (MATLAB's default stream, NumPy `RandomState(5489)`) to within 6e-17.
- The recipe is `min + b * rand`: `min` is the smallest value of the same column among the other rows (it equals that value to 1.4e-17 and 2.1e-17), and `b` is a constant per column (0.0829 and 0.0536). The two blocks are adjacent in the stream (draws 130-138 for `Odd/Even`, 139-147 for `Halves`).
- The paper presents these columns as per-trial decoding accuracies from the rats' hippocampal recordings. It does not say any value was simulated or drawn at random; random numbers are mentioned only for the chance-level permutations.
- The other 45 rows of each column, and the `Quarters` and `Leave-one-out` columns, are not reproduced by any generator we tried (`screen/`, `checks.py`).

## Paper

Babak Shahbaba, Lingge Li, Forest Agostinelli, Mansi Saraf, Keiland W. Cooper, Derenik Haghverdian, Gabriel A. Elias, Pierre Baldi, Norbert J. Fortin. "Hippocampal ensembles represent sequential relationships among an extended sequence of nonspatial events". *Nature Communications* 13, 787 (2022).
DOI: [10.1038/s41467-022-28057-6](https://doi.org/10.1038/s41467-022-28057-6). Europe PMC: [PMC8825855](https://europepmc.org/article/PMC/PMC8825855).

## Table or Dataset

Source data workbook `41467_2022_28057_MOESM4_ESM.xlsx`, sheet `Suppl. Fig. 7c`: a header "Reconstructed time accuracy" over four columns, `Halves`, `Quarters`, `Odd/Even` and `Leave-one-out`, with 54, 50, 54 and 55 values (sheet rows 3-56, 3-52, 3-56, 3-57). The transcription is `Suppl_Fig_7c_Reconstructed_time_accuracy.csv`; the cell values are stored as 15-significant-digit numbers.

What the paper says they are:

- Supplementary Fig. 7 legend (supplementary information PDF, `41467_2022_28057_MOESM1_ESM.pdf`): "Reconstructed time accuracy on odor A across training-testing groupings, with results from the leave-one-out cross-validation (the main approach used in the paper) shown as a reference. All training-testing splits resulted in reconstructed time accuracy that was significantly above chance (chance determined by random permutations). Bars depict mean ± SEM (halves: n=54 trials; quarters: n=50 trials; odd/even: n=54 trials; leave-one-out: n=55 trials; trial data pooled across subjects)".
- Methods, "Accuracy of reconstructed time": "for each trial's reconstructed time matrix, we calculated the correlation across rows and columns of the same index (one correlation value per row-column pair) and the mean of these correlation values represented the accuracy of reconstructed time on that specific trial."
- Results (control analyses): "we split the data into halves (three different types: first vs second half, Q1&Q3 vs Q2&Q4, and odd vs even trials)" and "time decoding accuracy was still significantly above permutation levels (Supplementary Fig. 7)".
- Data availability: "The data used in this study have been deposited at 10.7280/D14X30". "Source data are provided with this paper." Code availability: "All pre-processing and analyses were performed using Python 3.6, Matlab 2019b, and Prism 9."

## Finding

```matlab
rng('default');                       % Mersenne Twister, seed 5489 (NumPy: RandomState(5489))
u = rand(148, 1);
oddeven = min(OddEven(3:47)) + 0.0535659413034479 * u(131:139);   % sheet rows 48-56 of 'Odd/Even'
halves  = min(Halves(3:47))  + 0.08289525208989175 * u(140:148);  % sheet rows 48-56 of 'Halves'
```

```python
u = np.random.RandomState(5489).random_sample(148)
oddeven = lo_oddeven + 0.0535659413034479  * u[130:139]
halves  = lo_halves  + 0.08289525208989175 * u[139:148]
```

- Each column is a uniform draw on `[min, min + b)`: [0.0175, 0.1004) for `Halves` and [0.0445, 0.0981) for `Odd/Even`. `min` is read from the same column, not fitted (checks 2).
- The 18 values come from 18 consecutive draws (130-147) of one stream, `Odd/Even` first and `Halves` second.
- `b` was fitted from the nine published values of each column, so each block has two free parameters and seven independent matches; the intercept equalling the column minimum, in both columns, is a further match. No other start position in the first 6000 draws fits either block (best other misfit 0.31-0.32 of the rows' spread, against 2e-15 at the true position; check 3).
- Not derived columns: the matched cells are the published values themselves, not sums or ratios of others.
- The paper does not say these values were simulated, generated or drawn at random.

Run `python replay.py`; it ends with

`18 of 18 published cells reproduced (tolerance 1e-12).`

(`octave --no-gui --quiet replay.m` ends with `18 of 18 published cells reproduced in MATLAB/Octave.`)

## Published vs generated values

Sheet rows 48-56 (the full set of rows regenerated; all other rows are in the CSV only). Values are shown to 12 significant digits; `compare.csv` has the exact numbers and differences.

<table>
<tr><th rowspan="2">Sheet row</th><th colspan="3">Halves</th><th colspan="3">Odd/Even</th></tr>
<tr><th>stream position</th><th>published</th><th>generated</th><th>stream position</th><th>published</th><th>generated</th></tr>
<tr><td>48</td><td>139</td><td>0.029561037249</td><td>0.029561037249</td><td>130</td><td>0.0676045739638</td><td>0.0676045739638</td></tr>
<tr><td>49</td><td>140</td><td>0.0882572022527</td><td>0.0882572022527</td><td>131</td><td>0.0932751817957</td><td>0.0932751817957</td></tr>
<tr><td>50</td><td>141</td><td>0.0691103896469</td><td>0.0691103896469</td><td>132</td><td>0.0542362934487</td><td>0.0542362934487</td></tr>
<tr><td>51</td><td>142</td><td>0.0466372587942</td><td>0.0466372587942</td><td>133</td><td>0.0586263377465</td><td>0.0586263377465</td></tr>
<tr><td>52</td><td>143</td><td>0.0600909227009</td><td>0.0600909227009</td><td>134</td><td>0.0522914186851</td><td>0.0522914186851</td></tr>
<tr><td>53</td><td>144</td><td>0.0508529509582</td><td>0.0508529509582</td><td>135</td><td>0.0517841266334</td><td>0.0517841266334</td></tr>
<tr><td>54</td><td>145</td><td>0.0238422507667</td><td>0.0238422507667</td><td>136</td><td>0.0910599415744</td><td>0.0910599415744</td></tr>
<tr><td>55</td><td>146</td><td>0.0374328827379</td><td>0.0374328827379</td><td>137</td><td>0.0755479081046</td><td>0.0755479081046</td></tr>
<tr><td>56</td><td>147</td><td>0.0277675268992</td><td>0.0277675268992</td><td>138</td><td>0.0739492655011</td><td>0.0739492655011</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Column lengths** match the legend: 54, 50, 54, 55 values.
2. **Exact fit.** Fitting intercept and slope freely to the nine rows gives a residual of at most 6.9e-17 (`Halves`, draws 139-147) and 5.6e-17 (`Odd/Even`, draws 130-138). The fitted intercepts, 0.017544972708585488 and 0.04449548620440458, equal the smallest value in sheet rows 3-47 of the same column (0.0175449727085855 and 0.0444954862044046) to within 1.4e-17 and 2.1e-17.
3. **Uniqueness of the position.** Scanning every start position of the first 6000 draws, only 139 (`Halves`) and 130 (`Odd/Even`) fit; the next best fits leave a relative misfit of 0.323 and 0.314.
4. **Nothing else matches.** No other window of 6 consecutive rows in any of the four columns is an affine function of 6 consecutive draws of the first 6000 (`Quarters`: 0 windows, `Leave-one-out`: 0, rows 3-47 of `Halves` and `Odd/Even`: 0). `rngdetect screen` (CPU, all generator families of the main index) on rows 3-47 of `Halves` and `Odd/Even`, and on all of `Quarters` and `Leave-one-out`, also reports nothing (`screen/out_*`).
5. **Where the generated values sit.** 36 of the 45 other `Halves` values lie inside the generated interval [0.0175, 0.1004), and 32 of 45 `Odd/Even` values inside [0.0445, 0.0981). The generated rows have means 0.0482 (`Halves`) and 0.0687 (`Odd/Even`), against 0.0695 and 0.0821 for rows 3-47.
6. **Counts.** The paper's per-subject degrees of freedom in Fig. 2e (t(11), t(6), t(13), t(11), t(9), Results) imply 12, 7, 14, 12, 10 sequences, 55 in all; the first four subjects account for 45, which leaves 9 for `Halves` and `Odd/Even`. The sheet has no subject labels and Fig. 2e is a different panel, so this is a count only.
7. **Scale constants.** No range, SD, mean or maximum of any run of the other rows equals `b` or `a + b` to 1e-6 (0 matches).

## Not explained

- Rows 3-47 of `Halves` and `Odd/Even`, all of `Quarters` and all of `Leave-one-out`: not reproduced (checks 4); they could come from the recordings, from a different generator or seed that the index does not cover, or from a transformation we did not try.
- The constants `b` (0.0829 and 0.0536). They are not the range, SD or any simple statistic of the other rows that we tried (`checks.py`, check 7: 0 matches to 1e-6 among the tested statistics of runs of the other rows).
- Draws 0-129 of the stream, and anything after draw 147, are not matched to any cell of this workbook.
- Why the same nine-row block position (the last nine rows) is affected in two columns.
- The paper contains no statistic computed from these specific cells (the legend gives n and bars of mean ± SEM only), so no recomputed summary could be compared.

## Open checks

- Compare the deposited dataset (10.7280/D14X30) and the analysis code (10.5281/zenodo.5579785) with the source-data workbook for these rows. We did not download them.
- Whether the last nine rows belong to one subject (the per-subject counts suggest 9 sequences for the fifth subject; the sheet gives no labels).
- Whether the figure bars in Supplementary Fig. 7b include these rows (they should: the legend gives n=54).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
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
| F1B1 | 41467_2022_28057_MOESM4_ESM.xlsx [Suppl. Fig. 7c], column 'Reconstructed time accuracy' | `np.random.seed(5489)`, then `0.0175449727 + 0.0828952521 * np.random.random_sample(148)` | `rng('default')`, then `0.0175449727 + 0.0828952521 * rand(148, 1)` | 139–147 | 9 of 9 |
| F1B2 | 41467_2022_28057_MOESM4_ESM.xlsx [Suppl. Fig. 7c], column 'Odd/Even' | `np.random.seed(5489)`, then `0.0444954862 + 0.0535659413 * np.random.random_sample(139)` | `rng('default')`, then `0.0444954862 + 0.0535659413 * rand(139, 1)` | 130–138 | 9 of 9 |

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
| `Suppl_Fig_7c_Reconstructed_time_accuracy.csv` | the sheet `Suppl. Fig. 7c`, transcribed |
| `replay.py` | NumPy replay; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | MATLAB / GNU Octave replay and the Octave generator state |
| `checks.py` | fit, uniqueness, window scans, counts |
| `compare.csv` | published, generated and difference for the 18 cells |
| `screen/` | CSV inputs and saved `rngdetect screen` output for the columns that did not match |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This work was supported by NIH (awards R01-MH115697, R01-DC017687, and T32-DC010775), NSF (awards CAREER IOS-1150292, DGE-1839285, and BCS-1439267), and the Whitehall Foundation (award 2010-05-84)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
