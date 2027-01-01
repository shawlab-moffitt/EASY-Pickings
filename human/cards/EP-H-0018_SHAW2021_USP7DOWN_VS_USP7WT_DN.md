# SHAW2021_USP7DOWN_VS_USP7WT_DN

**EP-H-0018 v1 | human | draft**

> **Caution:** The samples of USP7wt vary much more than the others, so this group may be mixed.

## What it is

- **Kind of set:** Response to losing a gene (cause is known)
- **Question:** Which genes are lower in USP7down than in USP7wt?
- **Cells:** Jurkat cells (human T-ALL cell line) with an shRNA against USP7
- **Compared:** USP7down with USP7wt
- **Measured:** RNA, by RNA-seq, tested with limma, 6 against 4 samples
- **Direction:** lower in USP7down than in USP7wt
- **Genes:** 200 of 987 that passed
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Lower DNTT, SPINK2, RAG2, CD4, and CCR8 suggest reduced expression of a precursor or T-cell-associated program. Lower PFKFB4, ALDOC, PDK1, BNIP3, and NDRG1, alongside hypoxia and glycolysis enrichment, suggest reduced hypoxia- and metabolism-associated expression.

**What else could cause it:** Differences in cell maturation or mixture could affect DNTT, RAG2, CD4, and CCR8. Oxygen availability, nutrient conditions, growth state, or sample handling could alter hypoxia, glycolysis, and stress-responsive genes.

**What it can't tell you:** This comparison cannot establish that USP7 reduction directly suppresses these programs or determine whether metabolic activity or oxygen levels changed. It cannot separate changes within cells from shifts in Jurkat cell lines.

**What would confirm it:** Measure DNTT, RAG2, PFKFB4, ALDOC, and BNIP3 in independent samples and assess oxygen and glycolytic activity under matched culture conditions.

This text was drafted with gpt-6-luna, an AI model.

## Evidence

**Strongest genes:** PFKFB4 (0.10×), BHLHE40 (0.12×), DNTT (0.12×), AC247036.1 (0.14×), SPINK2 (0.14×), CDHR1 (0.15×), LINC01226 (0.16×), PPFIA4 (0.16×), NRN1 (0.16×), LDC1P (0.17×), ALDOC (0.17×), MAL (0.18×)

**Repeat:** Not repeated yet: this comparison comes from one experiment.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| Hypoxia | 30 of 129 | 15.7× | 4e-26 |
| MTORC1 signaling | 16 of 181 | 6.0× | 3e-07 |
| Glycolysis | 14 of 148 | 6.4× | 7e-07 |
| Cholesterol homeostasis | 8 of 57 | 9.5× | 2e-05 |
| TNFA signaling via NFKB | 10 of 131 | 5.2× | 0.0003 |
| Estrogen response early | 9 of 116 | 5.2× | 0.0005 |

**Themes in the full list of 987 genes that passed:** Hypoxia (51 of 129, FDR 2e-23), Cholesterol homeostasis (22 of 57, FDR 6e-10), MTORC1 signaling (38 of 181, FDR 4e-08), TNFA signaling via NFKB (27 of 131, FDR 9e-06)

## How to use it

- Use the measured genes as the background: `human/background/shaw2021_usp7down_vs_usp7wt.txt` (13,496 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.

## Source

Shaw TI, Dong L, Tian L, et al. Sci Rep 2021. PMID 33664368. https://doi.org/10.1038/s41598-021-84647-2. GSE148522.

Every tested gene: `studies/shaw2021/results/all_comparisons.csv`, comparison `USP7down_vs_USP7wt`.
