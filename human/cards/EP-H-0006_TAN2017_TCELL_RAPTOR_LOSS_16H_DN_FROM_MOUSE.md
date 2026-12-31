# TAN2017_TCELL_RAPTOR_LOSS_16H_DN_FROM_MOUSE

**EP-H-0006 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0006.

## What it is

- **Kind of set:** Response to losing a gene (cause is known)
- **Question:** Which proteins are lower at 16 hours when T cells lack Raptor (mTORC1)?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** Raptor knockout cells activated for 16 h with normal cells activated for 16 h
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** lower in Raptor knockout cells activated for 16 h than in normal cells activated for 16 h
- **Genes:** 187 (from 200 mouse genes; 13 lost in conversion)
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

T cells that fail to enter the cell cycle. DNA copying and cell division genes (E2F targets, G2M checkpoint) dominate.

**What else could cause it:** Anything that stops T cells dividing gives a similar pattern, so a match does not point to mTORC1 by itself.

**What it can't tell you:** Which proteins mTORC1 controls directly. Most of these fall because the cells do not start dividing.

**What would confirm it:** Measure mTORC1 activity itself, for example phosphorylated S6 or 4E-BP1.

## Evidence

**Strongest genes:** MCM10 (0.15×), DTL (0.15×), CDC6 (0.16×), SCD (0.20×), UHRF1 (0.21×), RPTOR (0.22×), CHAF1B (0.23×), CHAF1A (0.24×), HELLS (0.25×), SKA3 (0.29×), TRAIP (0.30×), CHEK1 (0.30×)

**Genes from the reviewed facts:** RPTOR (0.22×), PDCD1 (0.52×)

**Repeat:** No repeat of the knockout is included. In the separate time course, 108 of the 140 genes measured there rise with normal activation. 11 of 200 already differ the same way in resting cells.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| E2F targets | 29 of 163 | 7.6× | 2e-16 |
| G2M checkpoint | 21 of 145 | 6.2× | 4e-10 |
| MTORC1 signaling | 11 of 155 | 3.0× | 0.02 |

**Themes in the full list of 466 genes that passed:** E2F targets (44 of 163, FDR 3e-18), G2M checkpoint (29 of 145, FDR 1e-08), MTORC1 signaling (28 of 155, FDR 2e-07), MYC targets V2 (15 of 54, FDR 1e-06)

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment2.txt` (7,975 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `RaptorKO_vs_WT_16h`.
