# SHAW2021_USP7DOWN_VS_USP7WT_UP

**EP-H-0017 v1 | human | draft**

> **Caution:** The samples of USP7wt vary much more than the others, so this group may be mixed.

## What it is

- **Kind of set:** Response to losing a gene (cause is known)
- **Question:** Which genes are higher in USP7down than in USP7wt?
- **Cells:** Jurkat cells (human T-ALL cell line) with an shRNA against USP7
- **Compared:** USP7down with USP7wt
- **Measured:** RNA, by RNA-seq, tested with limma, 6 against 4 samples
- **Direction:** higher in USP7down than in USP7wt
- **Genes:** 200 of 1144 that passed
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Higher SH3BP5, KLF2, EOMES, TRGC2, TRGV8, TRGV7, S1PR1, GZMK, NKG7, CCR7, and ITGB7 suggest a T-cell differentiation, trafficking, and cytotoxicity-associated expression pattern. MYC target enrichment also suggests increased expression of growth-related programs.

**What else could cause it:** The pattern could reflect differences in T-cell state or leukemia cell line, including the proportions of cells expressing T-cell receptor genes, GZMK, and NKG7. Growth conditions or sample handling could also affect MYC targets and RNA-processing genes.

**What it can't tell you:** This comparison cannot show that USP7 reduction directly causes these changes or identify the underlying regulatory mechanism. It also cannot distinguish altered expression within cells from differences in the Jurkat cell lines.

**What would confirm it:** Measure the highlighted T-cell genes and MYC targets in independent USP7down and USP7wt samples, with Jurkat cell lines assessed by flow cytometry.

This text was drafted with gpt-6-luna, an AI model.

## Evidence

**Strongest genes:** SH3BP5 (10.2×), KLF2 (6.1×), PI16 (5.1×), KRT1 (4.7×), EOMES (4.6×), TRGC2 (4.5×), TRGV8 (4.2×), DPF3 (4.0×), TRGV7 (3.9×), MIR3190 (3.9×), S1PR1 (3.9×), LINC00304 (3.8×)

**Repeat:** Not repeated yet: this comparison comes from one experiment.

**Similar sets from other studies:**

| Set | Shared genes | Times expected | P |
|---|---|---|---|
| TAN2017_TCELL_TIME_0hr_2hrNC_8hrUP_16hrUP_FROM_MOUSE (EP-H-0011) | 20 of 147 | 8.0× | 3.1e-13 |
| TAN2017_TCELL_ACTIVATION_16H_UP_FROM_MOUSE (EP-H-0004) | 14 of 134 | 6.1× | 4.8e-08 |

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| MYC targets V2 | 19 of 54 | 23.7× | 4e-20 |
| MYC targets V1 | 12 of 199 | 4.1× | 0.001 |
| Estrogen response early | 7 of 116 | 4.1× | 0.03 |

**Themes in the full list of 1144 genes that passed:** MYC targets V2 (37 of 54, FDR 7e-26), MYC targets V1 (49 of 199, FDR 1e-10), MTORC1 signaling (41 of 181, FDR 7e-08), UV response up (27 of 120, FDR 3e-05)

## How to use it

- Use the measured genes as the background: `human/background/shaw2021_usp7down_vs_usp7wt.txt` (13,496 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.

## Source

Shaw TI, Dong L, Tian L, et al. Sci Rep 2021. PMID 33664368. https://doi.org/10.1038/s41598-021-84647-2. GSE148522.

Every tested gene: `studies/shaw2021/results/all_comparisons.csv`, comparison `USP7down_vs_USP7wt`.
