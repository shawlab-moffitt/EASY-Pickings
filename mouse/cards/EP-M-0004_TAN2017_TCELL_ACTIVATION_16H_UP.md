# TAN2017_TCELL_ACTIVATION_16H_UP

**EP-M-0004 v1 | mouse | draft**

## What it is

- **Kind of set:** Response to a stimulus (late)
- **Question:** Which proteins are higher after 16 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 16 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** higher in cells activated for 16 h than in resting cells (0 h)
- **Genes:** 200 of 1460 that passed
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

The result of T cell activation: IL-2/STAT5 signaling, cholesterol synthesis and MYC targets, as cells get ready to grow and divide.

**What else could cause it:** Other fast-growing cells, including tumor cells, share the growth part of this set (cholesterol synthesis, ribosome production, MYC targets).

**What it can't tell you:** What drives activation. LCK, ZAP-70 and Raptor are needed but hardly change, so they are not in this set. PD-1 rises here because of activation; that is not evidence of exhaustion.

**What would confirm it:** Check T cell markers and the resting genes (set 5), and compare with a proliferation set such as E2F targets.

## Evidence

**Strongest genes:** Il2ra (18.4×), Spry1 (13.4×), Fosl1 (11.2×), Tnfsf8 (10.6×), Crabp2 (9.9×), Odc1 (9.7×), Amd1 (8.5×), Irf4 (8.1×), Pdcd1 (7.9×), Tnfsf11 (7.9×), Psmb5 (7.9×), Lyar (7.8×)

**Genes from the reviewed facts:** Il2ra (18.4×), Pdcd1 (7.9×), Il2 (5.7×), Cd69 (5.5×), Cd274 (4.4×), Myc (3.5×)

**Repeat:** 167 of the 186 genes also measured in the paper's second experiment passed the same rule there at 16 h (90%; 23% of all shared genes did). Same lab and paper, so not an independent repeat.

**Similar sets from other studies:**

| Set | Shared genes | Times expected | P |
|---|---|---|---|
| SHAW2021_USP7DOWN_VS_USP7WT_UP_FROM_HUMAN (EP-M-0017) | 14 of 112 | 6.1× | 4.6e-08 |

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| IL2 STAT5 signaling | 16 of 104 | 6.3× | 2e-07 |
| Cholesterol homeostasis | 6 of 49 | 5.0× | 0.03 |
| MYC targets V2 | 6 of 56 | 4.4× | 0.03 |
| TNFA signaling via NFKB | 8 of 97 | 3.4× | 0.03 |

**Themes in the full list of 1460 genes that passed:** MYC targets V2 (41 of 56, FDR 5e-18), MYC targets V1 (66 of 184, FDR 6e-08), TNFA signaling via NFKB (41 of 97, FDR 2e-07), MTORC1 signaling (56 of 155, FDR 3e-07)

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment1.txt` (8,239 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `16h_vs_0h`.
