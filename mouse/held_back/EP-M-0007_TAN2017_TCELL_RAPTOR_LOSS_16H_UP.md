# TAN2017_TCELL_RAPTOR_LOSS_16H_UP

**EP-M-0007 v1 | mouse | draft**

> **Held back. Not in the gene set file.** Probably shows other cell types and not an effect of losing Raptor. The list holds many antibody genes from B cells and mast cell or basophil proteases (Mcpt8, Prss34, Cpa3), and most of it is already higher in resting knockout cells before activation.

## What it is

- **Kind of set:** Held back: probably a different mix of cells
- **Question:** Which proteins are higher at 16 hours when T cells lack Raptor (mTORC1)?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** Raptor knockout cells activated for 16 h with normal cells activated for 16 h
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** higher in Raptor knockout cells activated for 16 h than in normal cells activated for 16 h
- **Genes:** 200 of 282 that passed
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Do not use as a Raptor signature.

**What else could cause it:** A small number of B cells, mast cells or basophils in the knockout samples would explain it.

**What it can't tell you:** Whether any of these proteins rise inside T cells.

**What would confirm it:** Repeat with more strictly purified T cells, or check the genes in single-cell data.

## Evidence

**Strongest genes:** Igkv8-19 (16.0×), Prss34 (10.2×), Igkv14-111 (10.0×), Mcpt8 (9.4×), Igkv1-117 (8.1×), Igha (7.7×), Ighv1-52 (7.0×), Ighv1-12 (6.6×), 2010002M12Rik (6.6×), Ca1 (6.4×), Ighv1-42 (6.4×), Car1 (6.2×)

**Repeat:** No repeat of the knockout is included. In the separate time course, 16 of the 142 genes measured there rise with normal activation. 116 of 200 already differ the same way in resting cells.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| Interferon gamma response | 18 of 128 | 6.2× | 2e-08 |
| Hypoxia | 14 of 108 | 5.7× | 3e-06 |
| Interferon alpha response | 11 of 68 | 7.2× | 5e-06 |
| Complement | 12 of 110 | 4.8× | 8e-05 |
| IL2 STAT5 signaling | 12 of 113 | 4.7× | 8e-05 |
| Apoptosis | 11 of 97 | 5.0× | 9e-05 |

**Themes in the full list of 282 genes that passed:** Interferon gamma response (25 of 128, FDR 9e-12), Interferon alpha response (16 of 68, FDR 6e-09), Hypoxia (16 of 108, FDR 4e-06), Complement (14 of 110, FDR 1e-04)

## How to use it

Don't use this set to interpret data.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `RaptorKO_vs_WT_16h`.
