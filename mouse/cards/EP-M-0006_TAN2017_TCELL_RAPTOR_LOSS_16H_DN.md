# TAN2017_TCELL_RAPTOR_LOSS_16H_DN

**EP-M-0006 v1 | mouse | draft**

## What it is

- **Kind of set:** Response to losing a gene (cause is known)
- **Question:** Which proteins are lower at 16 hours when T cells lack Raptor (mTORC1)?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** Raptor knockout cells activated for 16 h with normal cells activated for 16 h
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** lower in Raptor knockout cells activated for 16 h than in normal cells activated for 16 h
- **Genes:** 200 of 466 that passed
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

T cells that fail to enter the cell cycle. DNA copying and cell division genes (E2F targets, G2M checkpoint) dominate.

**What else could cause it:** Anything that stops T cells dividing gives a similar pattern, so a match does not point to mTORC1 by itself.

**What it can't tell you:** Which proteins mTORC1 controls directly. Most of these fall because the cells do not start dividing.

**What would confirm it:** Measure mTORC1 activity itself, for example phosphorylated S6 or 4E-BP1.

## Evidence

**Strongest genes:** Mcm10 (0.15×), Dtl (0.15×), Cdc6 (0.16×), Scd2 (0.20×), Uhrf1 (0.21×), Rptor (0.22×), Chaf1b (0.23×), Chaf1a (0.24×), Hells (0.25×), Igkv12-89 (0.25×), Ska3 (0.29×), Traip (0.30×)

**Genes from the reviewed facts:** Rptor (0.22×), Pdcd1 (0.52×)

**Repeat:** No repeat of the knockout is included. In the separate time course, 108 of the 140 genes measured there rise with normal activation. 11 of 200 already differ the same way in resting cells.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| E2F targets | 28 of 163 | 7.6× | 1e-15 |
| G2M checkpoint | 20 of 142 | 6.2× | 1e-09 |
| MTORC1 signaling | 10 of 154 | 2.9× | 0.04 |

**Themes in the full list of 466 genes that passed:** E2F targets (43 of 163, FDR 1e-17), G2M checkpoint (28 of 142, FDR 2e-08), MTORC1 signaling (27 of 154, FDR 4e-07), MYC targets V2 (15 of 55, FDR 1e-06)

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment2.txt` (8,861 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `RaptorKO_vs_WT_16h`.
