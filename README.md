# 2025 MCM Problem B — Sustainable Tourism

This repository contains team 2503068's final submission, datasets, model scripts, and figures. The engineering layout follows the four tasks in the paper. Within each problem directory, source code, CSV inputs, intermediate data, and figures are kept together so that scripts do not depend on the current working directory.

The final paper and the original problem statement are in [`paper/`](paper/). The PDF documents and existing figures are preserved outputs; running a plotting script may replace the corresponding PNG in its problem directory.

## Environment

- Python 3.12
- Install dependencies with `python -m pip install -r requirements.txt`.
- Scripts use `Path(__file__).resolve().parent`, so they can be launched from the repository root or another working directory.

## Problem 1 — Juneau

Directory: [`problems/problem_1_juneau/`](problems/problem_1_juneau/)

| Script | Input | Output |
| --- | --- | --- |
| `fit_glacier_melt.py` | `juneau_historical.csv` | `glacier_melt_fit.png` |
| `plot_revenue_and_environment.py` | `juneau_historical.csv` | `revenue_fit.png`, `co2_fit_residuals.png`, `co2_correlation_heatmap.png` |
| `fit_social_satisfaction.py` | `juneau_historical.csv` | `social_satisfaction_fit.png`, `social_satisfaction_heatmap.png` |
| `plot_top_policies.py` | `juneau_policy_scores.csv` | `top_five_policies.png` |
| `plot_sensitivity_increase.py` | `juneau_policy_scores.csv` | `sensitivity_increase.png` |
| `plot_sensitivity_decrease.py` | `juneau_policy_scores.csv` | `sensitivity_decrease.png` |

`juneau_policy_index.csv` maps the 81 policy numbers to the four policy directions. The historical Excel workbooks and manually prepared normalization sheets are retained under [`archive/legacy_data/`](archive/legacy_data/).

Example:

```powershell
python problems/problem_1_juneau/plot_top_policies.py
```

## Problem 2 — Angkor Wat

Directory: [`problems/problem_2_angkor_wat/`](problems/problem_2_angkor_wat/)

| Script | Input | Output |
| --- | --- | --- |
| `simulate_policies.py` | Model constants embedded in the script | `angkor_policy_simulation.csv` |
| `plot_top_policies.py` | `angkor_policy_scores.csv` | `top_five_policies.png` |
| `plot_policy_heatmap.py` | `angkor_policy_scores.csv` | `policy_heatmap.png` |

`angkor_raw_indicators.csv`, `angkor_normalized_scores.csv`, and `angkor_weighted_scores.csv` preserve the original processing stages. The conversion from the simulation/normalization tables to `angkor_policy_scores.csv` was performed manually in the original project; no missing transformation logic has been invented during this refactor.

## Problem 3 — Khorog

Directory: [`problems/problem_3_khorog/`](problems/problem_3_khorog/)

| Script | Input | Output |
| --- | --- | --- |
| `plot_policy_trends.py` | `khorog_policy_scores.csv` | `policy_trends.png` |
| `plot_sensitivity.py` | `khorog_sensitivity.csv` | `sensitivity.png` |

`khorog_policy_scores.csv` contains the 20 valid rows from the original workbook. The policy descriptions previously stored as a malformed final CSV row are documented in [`REFACTOR_REPORT.md`](REFACTOR_REPORT.md).

## Problem 4 and shared code

- [`problems/problem_4_memo/`](problems/problem_4_memo/) contains the memo to the Juneau Tourism Council and its policy analysis workbook.
- [`shared/calculate_ahp_weights.py`](shared/calculate_ahp_weights.py) contains the AHP weight calculations used across cases.
- [`archive/`](archive/) contains drafts, duplicate figures, source workbooks, notes, and the earlier paper build. Active scripts do not depend on archived files.

## Reproducibility boundary

The refactor changes names, locations, path resolution, and random-number seeding only. It does not correct model formulas or reconstruct missing manual data-processing steps. See [`REFACTOR_REPORT.md`](REFACTOR_REPORT.md) for data provenance and known issues.
