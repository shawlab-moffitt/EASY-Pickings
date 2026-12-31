# TAN2017_TCELL_ACTIVATION_8H_UP

**EP-M-0002 v1 | mouse | draft**

## What it is

- **Kind of set:** Response to a stimulus (middle)
- **Question:** Which proteins are higher after 8 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 8 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** higher in cells activated for 8 h than in resting cells (0 h)
- **Genes:** 200 of 426 that passed
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

T cells that have received an activating signal and are preparing to grow: CD25, CD69, IL-2 and cyclin D rise together.

**What else could cause it:** Cytokines such as IL-2 can raise part of this set without a new antigen signal. Other activated white blood cells share many of these genes.

**What it can't tell you:** Whether the cells are dividing yet. PD-1 is in this set because activation switches it on; that is not evidence of exhaustion.

**What would confirm it:** Check that resting genes such as KLF2, SELL (CD62L) and S1PR1 fall in the same samples.

## Evidence

**Strongest genes:** Il2ra (9.8×), Atf3 (8.5×), Zfp36l1 (7.2×), Spry1 (7.1×), Ccnd2 (6.7×), Tnfsf8 (6.3×), Cd40lg (6.1×), Fosl2 (5.8×), Gbp2b (5.5×), Ccnd1 (5.4×), Irf4 (5.3×), Mfsd2a (5.3×)

**Genes from the reviewed facts:** Il2ra (9.8×), Cd69 (4.8×), Pdcd1 (4.7×), Il2 (4.3×), Myc (3.8×), Cd274 (3.5×)

**Repeat:** 159 of the 172 genes also measured in the paper's second experiment passed the same rule there at 16 h (92%; 23% of all shared genes did). That experiment has only a 16 h time point, so this shows whether the change lasts. Same lab and paper, so not an independent repeat.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| TNFA signaling via NFKB | 29 of 97 | 12.3× | 1e-22 |
| IL2 STAT5 signaling | 17 of 104 | 6.7× | 1e-08 |
| Inflammatory response | 12 of 67 | 7.4× | 9e-07 |
| UV response up | 11 of 104 | 4.4× | 0.0005 |
| Interferon gamma response | 12 of 127 | 3.9× | 0.0006 |
| Estrogen response late | 9 of 76 | 4.9× | 0.0007 |

**Themes in the full list of 426 genes that passed:** TNFA signaling via NFKB (36 of 97, FDR 2e-20), IL2 STAT5 signaling (21 of 104, FDR 1e-06), Inflammatory response (15 of 67, FDR 2e-05), MTORC1 signaling (22 of 155, FDR 2e-04)

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment1.txt` (8,239 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `8h_vs_0h`.
