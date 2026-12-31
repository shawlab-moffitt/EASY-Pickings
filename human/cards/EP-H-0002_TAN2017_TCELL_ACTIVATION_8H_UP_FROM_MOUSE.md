# TAN2017_TCELL_ACTIVATION_8H_UP_FROM_MOUSE

**EP-H-0002 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0002.

## What it is

- **Kind of set:** Response to a stimulus (middle)
- **Question:** Which proteins are higher after 8 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 8 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** higher in cells activated for 8 h than in resting cells (0 h)
- **Genes:** 178 (from 200 mouse genes; 22 lost in conversion)
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

T cells that have received an activating signal and are preparing to grow: CD25, CD69, IL-2 and cyclin D rise together.

**What else could cause it:** Cytokines such as IL-2 can raise part of this set without a new antigen signal. Other activated white blood cells share many of these genes.

**What it can't tell you:** Whether the cells are dividing yet. PD-1 is in this set because activation switches it on; that is not evidence of exhaustion.

**What would confirm it:** Check that resting genes such as KLF2, SELL (CD62L) and S1PR1 fall in the same samples.

## Evidence

**Strongest genes:** IL2RA (9.8×), ATF3 (8.5×), ZFP36L1 (7.2×), SPRY1 (7.1×), CCND2 (6.7×), TNFSF8 (6.3×), CD40LG (6.1×), FOSL2 (5.8×), GBP2 (5.5×), CCND1 (5.4×), IRF4 (5.3×), MFSD2A (5.3×)

**Genes from the reviewed facts:** IL2RA (9.8×), CD69 (4.8×), PDCD1 (4.7×), IL2 (4.3×), MYC (3.8×), CD274 (3.5×)

**Repeat:** 159 of the 172 genes also measured in the paper's second experiment passed the same rule there at 16 h (92%; 23% of all shared genes did). That experiment has only a 16 h time point, so this shows whether the change lasts. Same lab and paper, so not an independent repeat.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| TNFA signaling via NFKB | 30 of 98 | 12.8× | 3e-24 |
| IL2 STAT5 signaling | 17 of 104 | 6.8× | 7e-09 |
| Inflammatory response | 12 of 68 | 7.4× | 9e-07 |
| UV response up | 11 of 107 | 4.3× | 0.0006 |
| Interferon gamma response | 12 of 129 | 3.9× | 0.0006 |
| Estrogen response late | 9 of 75 | 5.0× | 0.0006 |

**Themes in the full list of 426 genes that passed:** TNFA signaling via NFKB (37 of 98, FDR 1e-21), IL2 STAT5 signaling (21 of 104, FDR 1e-06), Inflammatory response (15 of 68, FDR 2e-05), MYC targets V2 (12 of 55, FDR 2e-04)

**Independent human check:** Partly supported. It matches genes that rise in human cells at 2 h and 6 h, but by 24 h it matches genes that fall as well, as expected if many early genes rise only briefly.

Compared with RNA from human CD4 T cells activated in culture (GSE17974, PMID 20620947, sets from MSigDB C7).

| Human RNA set | Shared genes | Times expected | P |
|---|---|---|---|
| higher at 2 h than 0 h | 11 of 113 | 4.1× | 7.6e-05 |
| lower at 2 h than 0 h | 2 of 101 | 0.8× | 0.7 |
| higher at 6 h than 0 h | 12 of 151 | 3.3× | 0.00025 |
| lower at 6 h than 0 h | 3 of 84 | 1.5× | 0.33 |
| higher at 12 h than 0 h | 7 of 139 | 2.1× | 0.049 |
| lower at 12 h than 0 h | 6 of 82 | 3.1× | 0.013 |
| higher at 24 h than 0 h | 8 of 118 | 2.8× | 0.0072 |
| lower at 24 h than 0 h | 8 of 82 | 4.1× | 0.00073 |

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `8h_vs_0h`.
