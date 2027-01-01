# SHAW2021_USP7DOWN_VS_USP7WT_UP_FROM_HUMAN

**EP-M-0017 v1 | mouse | draft**

> **Measured in human, converted to mouse gene names.** Nothing here was measured in mouse cells. Human original: EP-H-0017.

> **Caution:** The samples of USP7wt vary much more than the others, so this group may be mixed.

## What it is

- **Kind of set:** Response to losing a gene (cause is known)
- **Question:** Which genes are higher in USP7down than in USP7wt?
- **Cells:** Jurkat cells (human T-ALL cell line) with an shRNA against USP7
- **Compared:** USP7down with USP7wt
- **Measured:** RNA, by RNA-seq, tested with limma, 6 against 4 samples
- **Direction:** higher in USP7down than in USP7wt
- **Genes:** 147 (from 200 human genes; 53 lost in conversion)
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Higher SH3BP5, KLF2, EOMES, TRGC2, TRGV8, TRGV7, S1PR1, GZMK, NKG7, CCR7, and ITGB7 suggest a T-cell differentiation, trafficking, and cytotoxicity-associated expression pattern. MYC target enrichment also suggests increased expression of growth-related programs.

**What else could cause it:** The pattern could reflect differences in T-cell state or leukemia cell line, including the proportions of cells expressing T-cell receptor genes, GZMK, and NKG7. Growth conditions or sample handling could also affect MYC targets and RNA-processing genes.

**What it can't tell you:** This comparison cannot show that USP7 reduction directly causes these changes or identify the underlying regulatory mechanism. It also cannot distinguish altered expression within cells from differences in the Jurkat cell lines.

**What would confirm it:** Measure the highlighted T-cell genes and MYC targets in independent USP7down and USP7wt samples, with Jurkat cell lines assessed by flow cytometry.

This text was drafted with gpt-6-luna, an AI model.

## Evidence

**Strongest genes:** Sh3bp5 (10.2×), Klf2 (6.1×), Pi16 (5.1×), Krt1 (4.7×), Eomes (4.6×), Trgc2 (4.5×), Dpf3 (4.0×), S1pr1 (3.9×), Kctd11 (3.6×), Gldc (3.6×), Hes1 (3.2×), Rrp12 (3.2×)

**Repeat:** Not repeated yet: this comparison comes from one experiment.

**Similar sets from other studies:**

| Set | Shared genes | Times expected | P |
|---|---|---|---|
| TAN2017_TCELL_TIME_0hr_2hrNC_8hrUP_16hrUP (EP-M-0011) | 20 of 147 | 8.0× | 2.9e-13 |
| TAN2017_TCELL_ACTIVATION_16H_UP (EP-M-0004) | 14 of 134 | 6.1× | 4.6e-08 |

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| MYC targets V2 | 19 of 54 | 24.3× | 2e-20 |
| MYC targets V1 | 12 of 185 | 4.5× | 0.0004 |
| Estrogen response early | 7 of 114 | 4.2× | 0.02 |
| Unfolded protein response | 6 of 103 | 4.0× | 0.04 |
| Allograft rejection | 6 of 105 | 3.9× | 0.04 |

**Themes in the full list of 1144 genes that passed:** MYC targets V2 (37 of 54, FDR 1e-25), MYC targets V1 (45 of 185, FDR 3e-09), MTORC1 signaling (40 of 173, FDR 1e-07), UV response up (26 of 115, FDR 5e-05)

## How to use it

- Use the measured genes as the background: `mouse/background/shaw2021_usp7down_vs_usp7wt.txt` (10,147 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.

## Source

Shaw TI, Dong L, Tian L, et al. Sci Rep 2021. PMID 33664368. https://doi.org/10.1038/s41598-021-84647-2. GSE148522.

Every tested gene: `studies/shaw2021/results/all_comparisons.csv`, comparison `USP7down_vs_USP7wt`.
