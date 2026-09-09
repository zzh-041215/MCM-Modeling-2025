# Refactor Report

## Preserved deliverables

| Deliverable | New path | SHA-256 |
| --- | --- | --- |
| Final submission | `paper/submission_b2503068.pdf` | `BE3D51538BE4651577C861F6E7897B36F52046DADDDA1CB62FDBE72C3846BCA5` |
| Problem statement | `paper/problem_statement.pdf` | `A5675BEA0D77F09AB684A6180776B0859B4F03BEC71DF29E2050C8000BC02E57` |

The two ZIP files already deleted in the working tree were not restored. The earlier `mcmthesis-demo(1).pdf` was moved to `archive/previous_paper/submission_previous_version.pdf`; it differs from the final PDF in a small number of summary phrases and pagination details.

## Data conversions

- `problems/problem_1_juneau/juneau_historical.csv` was exported as UTF-8 from `plots and figures/111.xlsx`. Its 20 rows and 11 columns are unchanged; surrounding whitespace was removed from the `Annual Revenue` column name. The root `111.xlsx` contained the same cell values and is archived as a duplicate.
- `problems/problem_3_khorog/khorog_policy_scores.csv` was exported as UTF-8 from the 20 valid rows of `Taijikstan.xlsx`. The unnamed first column was renamed `Year`.
- The legacy Khorog CSV contained a twenty-first row of policy descriptions and was not a clean numeric input. It is preserved as `archive/legacy_data/khorog_policy_scores_malformed.csv`.
- Existing active CSV files were renamed to ASCII `snake_case` names and kept beside their consuming scripts.

## Khorog policy descriptions

The malformed legacy row encoded the following descriptions:

1. Increase promotion, hold tax and environmental policy constant, increase infrastructure.
2. Increase promotion, decrease tax, increase environmental policy, decrease infrastructure.
3. Increase promotion, decrease tax, increase environmental policy, decrease infrastructure. This duplicates item 2 in the original notes.
4. Increase promotion, hold tax constant, increase environmental policy, hold infrastructure constant.
5. Increase promotion, decrease tax, increase environmental policy, hold infrastructure constant.

## Main path mapping

- `plots and figures/1` → `problems/problem_1_juneau`
- `plots and figures/2` → `problems/problem_2_angkor_wat`
- `plots and figures/3` → `problems/problem_3_khorog`
- `plots and figures/备忘录` → `problems/problem_4_memo`
- `plots and figures/normalization.py` → `shared/calculate_ahp_weights.py`
- Numbered `.1` directories and root `output*.png` files → `archive/duplicate_figures`
- Obsolete root scripts and `BBB.py` → `archive/draft_code`

## Known model and provenance issues left unchanged

These items may affect scientific results. They are documented rather than corrected so that the refactor does not silently change the paper's model or conclusions.

- `fit_glacier_melt.py` assigns `C_env` from the infrastructure-investment column, despite the variable name, and retains the original figure labels.
- `plot_revenue_and_environment.py` also assigns `C_env` from infrastructure investment. Its environmental evaluation call uses the original unusual argument order and labels environmental investment as `Co2`.
- `fit_social_satisfaction.py` retains the original scaling choices and sorts the observed satisfaction values before its reported R-squared calculation.
- `plot_top_policies.py` and the Angkor top-policy plot add synthetic noise before curve fitting. They now use a fixed seed of `42`, but newly generated images are not expected to match stochastic images embedded in the submitted PDF.
- `simulate_policies.py` retains the original visitor-change array `[-15000, 8000, 0, 8000, 15000]`, including the duplicated positive `8000` entry.
- The original project does not include complete code for producing `juneau_policy_scores.csv` or `angkor_policy_scores.csv` from the preceding raw simulation and normalization tables. Those files remain authoritative prepared inputs.
- Archived `legacy_policy_optimization.py` does not actually call `dual_annealing`; archived `legacy_policy_simulation.py` compares numeric policy values with string labels. Neither draft is part of the active workflow.

## Figure policy

Figures moved from the main `1`, `2`, and `3` directories are the active project copies. Alternative versions from `1.1`, `2.1`, `3.1`, and unnamed root outputs are preserved under `archive/duplicate_figures`. No existing PNG was regenerated during the directory refactor. The submitted PDF remains the authoritative record of the competition entry.

## Validation completed

- All 12 active Python scripts passed syntax parsing.
- All 10 active CSV files can be read as UTF-8.
- The converted Juneau and Khorog CSV values match their archived source workbooks.
- Active source contains no absolute Windows paths and does not reference `archive`.
- All active scripts ran successfully from outside the copied project directory with Matplotlib's non-interactive backend.
- The two plots that add synthetic noise produced identical SHA-256 hashes across consecutive runs after seeding.
- Fourteen tracked figures/previous-paper binaries match their pre-refactor Git blob hashes.
- The final paper and problem statement retain the SHA-256 hashes recorded above.
