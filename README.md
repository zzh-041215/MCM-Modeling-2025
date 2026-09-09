# 2025 MCM Problem B — Sustainable Tourism

本仓库保存了 2025 年美国大学生数学建模竞赛 B 题中，2503068 队关于旅游业可持续发展的论文、数据、模型代码和图表。研究以阿拉斯加 Juneau 为主案例，并将模型迁移到 Angkor Wat 和 Khorog，分别讨论过度旅游治理与欠开发景点推广问题。

最终论文和题目原文位于 [`paper/`](paper/)；代码按题目中的四个问题组织。每个问题使用的源代码、CSV 和对应图片放在同一目录，因此脚本不依赖当前工作目录。PDF 和现有图片是比赛期间保留下来的结果；重新运行绘图脚本可能替换对应问题目录内的 PNG。

## 研究目标与模型框架

模型试图在经济收益、生态保护、社会接受度和基础设施承载能力之间取得平衡，并回答两个问题：如何评价一个目的地当前的旅游可持续性，以及政府应怎样调整政策以改善未来 20 年的综合表现。

Juneau 模型使用四个政府可调变量：

- `Tv`：旅游税率；
- `Nv`：游客数量或游客数量上限；
- `Cenv`：环境保护投入；
- `Cinfra`：基础设施投入。

这些政策变量被转换为五个现实指标：旅游净收益、CO2 排放、冰川融化量、居民满意度和基础设施健康指数。随后将它们归并为四个 `[0, 1]` 区间内的评价指标：经济指标 `S1`、生态指标 `S2`、社会指标 `S3` 和基础设施指标 `S4`。其中生态指标综合了 CO2 排放与冰川融化量。

综合评分采用加权和：

```text
F = w1 * S1 + w2 * S2 + w3 * S3 + w4 * S4
```

Juneau 的 AHP 权重约为 `(0.4824, 0.2718, 0.1575, 0.0883)`；迁移到 Angkor Wat 后使用的权重约为 `(0.4617, 0.3130, 0.0611, 0.1643)`。权重分别对应经济、生态、社会和基础设施维度。

## 实现过程

1. **历史数据整理**：收集 2005—2024 年游客量、税率、财政收入、环境投入、基础设施投入、CO2 排放、冰川融化和居民满意度等数据。当前规范化的 Juneau 输入为 `juneau_historical.csv`。
2. **指标函数拟合**：使用带价格弹性衰减项的非线性收入模型描述税率、游客量和政府投入对旅游净收益的影响；使用幂函数表达单位游客环境投入的边际效应；使用 Logistic 模型表示拥堵、税率和基础设施对居民满意度的共同作用；基础设施健康指数定义为 `Cinfra / Nv`。
3. **统一量纲**：收益、居民满意度和基础设施健康属于正向指标，采用正向 min-max 归一化；CO2 排放和冰川融化属于负向指标，采用反向 min-max 归一化。生态评分 `S2` 是两个负向指标归一化结果的平均值。
4. **AHP 综合评价**：构造四维判断矩阵，按列归一化并取行均值得到权重，再计算综合可持续性评分 `F`。对应实现见 [`shared/calculate_ahp_weights.py`](shared/calculate_ahp_weights.py)。
5. **20 年政策模拟**：将税率、游客量、环境投入和基础设施投入分别设置为增加、不变、减少三种年度变化方向，枚举 `3^4 = 81` 种 Juneau 政策组合；逐年递推 2025—2044 年变量，计算每年的四维评分和综合评分，再比较长期平均表现。
6. **敏感性分析**：在其余政策保持不变时单独改变一个变量，观察综合评分随时间的变化，以区分短期敏感政策和长期稳定政策。
7. **模型迁移**：Angkor Wat 的政府投入空间有限，因此固定环境和基础设施投入，只对税率与游客量各设置五档变化，共比较 25 种组合；生态指标改用水污染，居民满意度以遗址修复率近似。Khorog 则引入推广投入 `P`，考察推广、税率、生态投入和基础设施投入对欠开发目的地的共同作用。
8. **政策输出**：将评分排名、趋势图和敏感性结果转化为面向 Juneau Tourism Council 的政策备忘录。原项目部分归一化、转置和汇总步骤由表格人工完成，缺失的处理代码没有在本次重构中反推补写。

## 重要结论

以下结论是最终论文中模型给出的结果，并非对原始模型进行独立复核后的新预测。

### Juneau

- 建议通过开发和宣传替代景点来分流游客，使游客规模总体保持稳定，而不是继续扩大核心景点客流。
- 适度提高旅游消费、住宿和交通相关税率。备忘录给出的方案是税率每年提高 `0.01%`，模型预计财政收入可提高约 `10%–15%`，每年增加约 50 万至 100 万美元税收。
- 建议每年增加约 20 万至 30 万美元环境投入，用于景区保护、废弃物管理和污染控制；论文目标是使 CO2 排放每年降低约 `3%–5%` 并减缓冰川融化。
- 限制新增商业设施和景区过度开发，将新增基础设施投入年度上限设为约 100 万美元，同时把现有设施维护预算提高约 `10%`。
- 敏感性分析表明税率调整会快速影响游客行为，但其综合效果较复杂；环境投入的作用更稳定、更适合长期政策。单纯长期压低游客数量可能降低经济维度，从而拉低综合评分。

### Angkor Wat

- 在 25 种税率—游客量组合中，论文评分最高的组合是每年减少 15,000 名游客，同时将税率降低 `0.02%`。
- 对经济基础较弱的遗产地，游客限流有助于降低生态和遗址保护压力，而较低税率有助于就业与旅游产业发展；核心是避免单纯依赖高税收或客流扩张。

### Khorog

- 欠开发目的地需要先提高推广投入来扩大知名度和税基，同时增加环境保护投入，避免游客增长带来的生态透支。
- 基础设施投入用于提升承载能力和游客体验；税率应动态调整，在价格竞争力与保护资金来源之间平衡。
- 单变量敏感性排序为 `Tv > P > Cenv ≈ Cinfra`：税率最敏感，推广投入具有明显的初期杠杆效应但存在边际递减，环境和基础设施投入见效较慢却决定长期可持续性。

## 模型优势与局限

- 优势是把经济、生态、社会与基础设施放进同一评分体系，并通过 20 年情景模拟和敏感性分析给出可比较的政策组合；相同框架也可以通过替换指标迁移到其他目的地。
- 局限是政策变量范围有限，未纳入全球经济波动、自然灾害等外部冲击；预测精度依赖历史数据质量；社会维度没有量化文化影响。
- 当前仓库保留了比赛时的模型逻辑。部分脚本存在变量命名、数据来源和手工处理链路方面的历史问题，详见 [`REFACTOR_REPORT.md`](REFACTOR_REPORT.md)。

## 运行环境

- Python 3.12
- Install dependencies with `python -m pip install -r requirements.txt`.
- Scripts use `Path(__file__).resolve().parent`, so they can be launched from the repository root or another working directory.

## 问题 1 — Juneau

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

## 问题 2 — Angkor Wat

Directory: [`problems/problem_2_angkor_wat/`](problems/problem_2_angkor_wat/)

| Script | Input | Output |
| --- | --- | --- |
| `simulate_policies.py` | Model constants embedded in the script | `angkor_policy_simulation.csv` |
| `plot_top_policies.py` | `angkor_policy_scores.csv` | `top_five_policies.png` |
| `plot_policy_heatmap.py` | `angkor_policy_scores.csv` | `policy_heatmap.png` |

`angkor_raw_indicators.csv`, `angkor_normalized_scores.csv`, and `angkor_weighted_scores.csv` preserve the original processing stages. The conversion from the simulation/normalization tables to `angkor_policy_scores.csv` was performed manually in the original project; no missing transformation logic has been invented during this refactor.

## 问题 3 — Khorog

Directory: [`problems/problem_3_khorog/`](problems/problem_3_khorog/)

| Script | Input | Output |
| --- | --- | --- |
| `plot_policy_trends.py` | `khorog_policy_scores.csv` | `policy_trends.png` |
| `plot_sensitivity.py` | `khorog_sensitivity.csv` | `sensitivity.png` |

`khorog_policy_scores.csv` contains the 20 valid rows from the original workbook. The policy descriptions previously stored as a malformed final CSV row are documented in [`REFACTOR_REPORT.md`](REFACTOR_REPORT.md).

## 问题 4 与共享代码

- [`problems/problem_4_memo/`](problems/problem_4_memo/) contains the memo to the Juneau Tourism Council and its policy analysis workbook.
- [`shared/calculate_ahp_weights.py`](shared/calculate_ahp_weights.py) contains the AHP weight calculations used across cases.
- [`archive/`](archive/) contains drafts, duplicate figures, source workbooks, notes, and the earlier paper build. Active scripts do not depend on archived files.

## 可复现性边界

The refactor changes names, locations, path resolution, and random-number seeding only. It does not correct model formulas or reconstruct missing manual data-processing steps. See [`REFACTOR_REPORT.md`](REFACTOR_REPORT.md) for data provenance and known issues.
