# SHAW2021_USP7DOWN_VS_USP7WT_DN_FROM_HUMAN

**EP-M-0018 v1 | mouse | draft**

> **Measured in human, converted to mouse gene names.** Nothing here was measured in mouse cells. Human original: EP-H-0018.

> **Caution:** The samples of USP7wt vary much more than the others, so this group may be mixed.

## What it is

- **Kind of set:** Response to losing a gene (cause is known)
- **Question:** Which genes are lower in USP7down than in USP7wt?
- **Cells:** Jurkat cells (human T-ALL cell line) with an shRNA against USP7
- **Compared:** USP7down with USP7wt
- **Measured:** RNA, by RNA-seq, tested with limma, 6 against 4 samples
- **Direction:** lower in USP7down than in USP7wt
- **Genes:** 134 (from 200 human genes; 66 lost in conversion)
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Lower DNTT, SPINK2, RAG2, CD4, and CCR8 suggest reduced expression of a precursor or T-cell-associated program. Lower PFKFB4, ALDOC, PDK1, BNIP3, and NDRG1, alongside hypoxia and glycolysis enrichment, suggest reduced hypoxia- and metabolism-associated expression.

**What else could cause it:** Differences in cell maturation or mixture could affect DNTT, RAG2, CD4, and CCR8. Oxygen availability, nutrient conditions, growth state, or sample handling could alter hypoxia, glycolysis, and stress-responsive genes.

**What it can't tell you:** This comparison cannot establish that USP7 reduction directly suppresses these programs or determine whether metabolic activity or oxygen levels changed. It cannot separate changes within cells from shifts in Jurkat cell lines.

**What would confirm it:** Measure DNTT, RAG2, PFKFB4, ALDOC, and BNIP3 in independent samples and assess oxygen and glycolytic activity under matched culture conditions.

This text was drafted with gpt-6-luna, an AI model.

## Evidence

**Strongest genes:** Pfkfb4 (0.10×), Bhlhe40 (0.12×), Dntt (0.12×), Spink2 (0.14×), Cdhr1 (0.15×), Ppfia4 (0.16×), Nrn1 (0.16×), Aldoc (0.17×), Mal (0.18×), Bnip3 (0.18×), Cd4 (0.19×), Gfra1 (0.19×)

**Repeat:** Not repeated yet: this comparison comes from one experiment.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| Hypoxia | 29 of 125 | 17.6× | 5e-27 |
| Glycolysis | 13 of 145 | 6.8× | 1e-06 |
| MTORC1 signaling | 14 of 173 | 6.1× | 1e-06 |
| Cholesterol homeostasis | 7 of 55 | 9.6× | 8e-05 |
| TNFA signaling via NFKB | 10 of 130 | 5.8× | 8e-05 |
| Estrogen response early | 9 of 114 | 6.0× | 0.0002 |

**Themes in the full list of 987 genes that passed:** Hypoxia (48 of 125, FDR 1e-23), Cholesterol homeostasis (21 of 55, FDR 2e-10), MTORC1 signaling (34 of 173, FDR 8e-08), TNFA signaling via NFKB (26 of 130, FDR 3e-06)

## How to use it

- Use the measured genes as the background: `mouse/background/shaw2021_usp7down_vs_usp7wt.txt` (10,147 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.

## Source

Shaw TI, Dong L, Tian L, et al. Sci Rep 2021. PMID 33664368. https://doi.org/10.1038/s41598-021-84647-2. GSE148522.

Every tested gene: `studies/shaw2021/results/all_comparisons.csv`, comparison `USP7down_vs_USP7wt`.
