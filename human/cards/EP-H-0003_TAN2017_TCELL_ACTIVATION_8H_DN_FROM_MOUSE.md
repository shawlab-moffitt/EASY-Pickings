# TAN2017_TCELL_ACTIVATION_8H_DN_FROM_MOUSE

**EP-H-0003 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0003.

## What it is

- **Kind of set:** Response to a stimulus (middle)
- **Question:** Which proteins are lower after 8 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 8 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** lower in cells activated for 8 h than in resting cells (0 h)
- **Genes:** 39 (from 46 mouse genes; 7 lost in conversion)
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Loss of the resting state. The set includes KLF2, SELL (CD62L) and S1PR1, which control T cell movement through lymph nodes.

**What else could cause it:** A different mix of cells: fewer naive T cells in a sample would also lower these genes. CD62L can be shed from the cell surface.

**What it can't tell you:** Whether falling KLF2 causes activation or only marks a change in movement. That is debated.

**What would confirm it:** Check that CD25 and CD69 rise in the same samples, and count naive and memory T cells.

## Evidence

**Strongest genes:** DAPL1 (0.32×), TXNIP (0.32×), F2RL1 (0.33×), RGS2 (0.33×), PIK3IP1 (0.35×), PDCD4 (0.38×), CYTIP (0.41×), S1PR1 (0.44×), CLU (0.47×), CA1 (0.50×), KLF2 (0.51×), MXD4 (0.52×)

**Genes from the reviewed facts:** S1PR1 (0.44×), KLF2 (0.51×), SELL (0.55×)

**Repeat:** 29 of the 36 genes also measured in the paper's second experiment passed the same rule there at 16 h (81%; 8% of all shared genes did). That experiment has only a 16 h time point, so this shows whether the change lasts. Same lab and paper, so not an independent repeat.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| Apoptosis | 5 of 98 | 9.7× | 0.007 |
| TNFA signaling via NFKB | 4 of 98 | 7.8× | 0.04 |

**Independent human check:** Weak. It matches genes that fall in human cells at 24 h only, with 5 shared genes.

Compared with RNA from human CD4 T cells activated in culture (GSE17974, PMID 20620947, sets from MSigDB C7).

| Human RNA set | Shared genes | Times expected | P |
|---|---|---|---|
| higher at 2 h than 0 h | 0 of 113 | 0.0× | 1 |
| lower at 2 h than 0 h | 2 of 101 | 3.8× | 0.098 |
| higher at 6 h than 0 h | 0 of 151 | 0.0× | 1 |
| lower at 6 h than 0 h | 0 of 84 | 0.0× | 1 |
| higher at 12 h than 0 h | 1 of 139 | 1.4× | 0.52 |
| lower at 12 h than 0 h | 1 of 82 | 2.3× | 0.35 |
| higher at 24 h than 0 h | 0 of 118 | 0.0× | 1 |
| lower at 24 h than 0 h | 5 of 82 | 11.6× | 6.2e-05 |

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `8h_vs_0h`.
