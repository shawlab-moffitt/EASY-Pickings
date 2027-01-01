# TAN2017_TCELL_ACTIVATION_16H_UP_FROM_MOUSE

**EP-H-0004 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0004.

## What it is

- **Kind of set:** Response to a stimulus (late)
- **Question:** Which proteins are higher after 16 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 16 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** higher in cells activated for 16 h than in resting cells (0 h)
- **Genes:** 162 (from 200 mouse genes; 38 lost in conversion)
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

The result of T cell activation: IL-2/STAT5 signaling, cholesterol synthesis and MYC targets, as cells get ready to grow and divide.

**What else could cause it:** Other fast-growing cells, including tumor cells, share the growth part of this set (cholesterol synthesis, ribosome production, MYC targets).

**What it can't tell you:** What drives activation. LCK, ZAP-70 and Raptor are needed but hardly change, so they are not in this set. PD-1 rises here because of activation; that is not evidence of exhaustion.

**What would confirm it:** Check T cell markers and the resting genes (set 5), and compare with a proliferation set such as E2F targets.

## Evidence

**Strongest genes:** IL2RA (18.4×), SPRY1 (13.4×), FOSL1 (11.2×), TNFSF8 (10.6×), CRABP2 (9.9×), ODC1 (9.7×), AMD1 (8.5×), IRF4 (8.1×), PDCD1 (7.9×), TNFSF11 (7.9×), PSMB5 (7.9×), LYAR (7.8×)

**Genes from the reviewed facts:** IL2RA (18.4×), PDCD1 (7.9×), IL2 (5.7×), CD69 (5.5×), CD274 (4.4×), MYC (3.5×)

**Repeat:** 167 of the 186 genes also measured in the paper's second experiment passed the same rule there at 16 h (90%; 23% of all shared genes did). Same lab and paper, so not an independent repeat.

**Similar sets from other studies:**

| Set | Shared genes | Times expected | P |
|---|---|---|---|
| SHAW2021_USP7DOWN_VS_USP7WT_UP (EP-H-0017) | 14 of 113 | 6.1× | 4.8e-08 |

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| IL2 STAT5 signaling | 16 of 104 | 7.1× | 3e-08 |
| TNFA signaling via NFKB | 9 of 98 | 4.2× | 0.007 |
| Cholesterol homeostasis | 6 of 49 | 5.6× | 0.01 |
| MYC targets V2 | 6 of 55 | 5.0× | 0.01 |

**Themes in the full list of 1460 genes that passed:** MYC targets V2 (41 of 55, FDR 1e-18), MYC targets V1 (71 of 192, FDR 2e-09), TNFA signaling via NFKB (42 of 98, FDR 7e-08), MTORC1 signaling (56 of 154, FDR 2e-07)

**Independent human check:** Partly supported. It matches genes that rise in human cells at 2, 6 and 24 h, but not at 12 h.

Compared with RNA from human CD4 T cells activated in culture (GSE17974, PMID 20620947, sets from MSigDB C7).

| Human RNA set | Shared genes | Times expected | P |
|---|---|---|---|
| higher at 2 h than 0 h | 9 of 113 | 3.7× | 0.00076 |
| lower at 2 h than 0 h | 1 of 101 | 0.5× | 0.89 |
| higher at 6 h than 0 h | 13 of 151 | 4.0× | 2.3e-05 |
| lower at 6 h than 0 h | 2 of 84 | 1.1× | 0.55 |
| higher at 12 h than 0 h | 4 of 139 | 1.3× | 0.36 |
| lower at 12 h than 0 h | 2 of 82 | 1.1× | 0.54 |
| higher at 24 h than 0 h | 9 of 118 | 3.5× | 0.001 |
| lower at 24 h than 0 h | 3 of 82 | 1.7× | 0.26 |

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `16h_vs_0h`.
