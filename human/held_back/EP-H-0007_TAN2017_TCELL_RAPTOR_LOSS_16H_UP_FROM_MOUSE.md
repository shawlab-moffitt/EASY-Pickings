# TAN2017_TCELL_RAPTOR_LOSS_16H_UP_FROM_MOUSE

**EP-H-0007 v1 | human | draft**

> **Held back. Not in the gene set file.** Probably shows other cell types and not an effect of losing Raptor. The list holds many antibody genes from B cells and mast cell or basophil proteases (Mcpt8, Prss34, Cpa3), and most of it is already higher in resting knockout cells before activation.

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0007.

## What it is

- **Kind of set:** Held back: probably a different mix of cells
- **Question:** Which proteins are higher at 16 hours when T cells lack Raptor (mTORC1)?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** Raptor knockout cells activated for 16 h with normal cells activated for 16 h
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** higher in Raptor knockout cells activated for 16 h than in normal cells activated for 16 h
- **Genes:** 155 (from 200 mouse genes; 45 lost in conversion)
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Do not use as a Raptor signature.

**What else could cause it:** A small number of B cells, mast cells or basophils in the knockout samples would explain it.

**What it can't tell you:** Whether any of these proteins rise inside T cells.

**What would confirm it:** Repeat with more strictly purified T cells, or check the genes in single-cell data.

## Evidence

**Strongest genes:** IGKV4-1 (16.0×), IGHV1-24 (7.0×), CA1 (6.2×), UBE2L6 (5.7×), IGKC (5.4×), SMR3A (4.5×), BPIFA2 (4.2×), GZMA (4.1×), PRG2 (4.1×), NNT (4.1×), FNIP2 (4.0×), EPX (3.3×)

**Repeat:** No repeat of the knockout is included. In the separate time course, 16 of the 142 genes measured there rise with normal activation. 116 of 200 already differ the same way in resting cells.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| Interferon gamma response | 18 of 131 | 7.1× | 3e-09 |
| Hypoxia | 14 of 109 | 6.6× | 5e-07 |
| Interferon alpha response | 11 of 70 | 8.1× | 1e-06 |
| Complement | 13 of 112 | 6.0× | 3e-06 |
| IL2 STAT5 signaling | 12 of 113 | 5.5× | 2e-05 |
| Apoptosis | 11 of 97 | 5.8× | 2e-05 |

**Themes in the full list of 282 genes that passed:** Interferon gamma response (26 of 131, FDR 6e-14), Interferon alpha response (17 of 70, FDR 1e-10), Hypoxia (16 of 109, FDR 7e-07), Complement (15 of 112, FDR 5e-06)

## How to use it

Don't use this set to interpret data.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `RaptorKO_vs_WT_16h`.
