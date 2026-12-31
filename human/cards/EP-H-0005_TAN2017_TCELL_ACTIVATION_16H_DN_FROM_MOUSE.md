# TAN2017_TCELL_ACTIVATION_16H_DN_FROM_MOUSE

**EP-H-0005 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0005.

## What it is

- **Kind of set:** Response to a stimulus (late)
- **Question:** Which proteins are lower after 16 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 16 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** lower in cells activated for 16 h than in resting cells (0 h)
- **Genes:** 143 (from 180 mouse genes; 37 lost in conversion)
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Loss of the resting, naive-like state. Hallmark sets explain little of this list, so describe it by its own genes (KLF2, S1PR1, IL7R, SELL, PDCD4).

**What else could cause it:** Fewer naive T cells in the sample. Loss of a small number of other cell types during culture can also lower proteins.

**What it can't tell you:** Whether each protein is made less, broken down faster, or diluted as cells grow.

**What would confirm it:** Check that set 4 goes up in the same samples, and count naive and memory T cells.

## Evidence

**Strongest genes:** F2RL1 (0.22×), DAPL1 (0.23×), PIK3IP1 (0.26×), TXNIP (0.26×), PDCD4 (0.30×), PPCDC (0.31×), ZNF831 (0.32×), CDKN1B (0.34×), CLU (0.36×), CA1 (0.37×), IL7R (0.38×), GLMP (0.38×)

**Genes from the reviewed facts:** S1PR1 (0.41×), SELL (0.51×), KLF2 (0.60×)

**Repeat:** 100 of the 133 genes also measured in the paper's second experiment passed the same rule there at 16 h (75%; 8% of all shared genes did). Same lab and paper, so not an independent repeat.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| Apoptosis | 8 of 98 | 4.2× | 0.03 |
| Inflammatory response | 6 of 68 | 4.6× | 0.05 |

**Independent human check:** Supported at 2 h and 24 h, where it matches genes that fall in human cells. Weaker at 6 h and absent at 12 h.

Compared with RNA from human CD4 T cells activated in culture (GSE17974, PMID 20620947, sets from MSigDB C7).

| Human RNA set | Shared genes | Times expected | P |
|---|---|---|---|
| higher at 2 h than 0 h | 1 of 113 | 0.5× | 0.89 |
| lower at 2 h than 0 h | 10 of 101 | 5.1× | 2.2e-05 |
| higher at 6 h than 0 h | 2 of 151 | 0.7× | 0.79 |
| lower at 6 h than 0 h | 5 of 84 | 3.1× | 0.023 |
| higher at 12 h than 0 h | 1 of 139 | 0.4× | 0.93 |
| lower at 12 h than 0 h | 2 of 82 | 1.3× | 0.47 |
| higher at 24 h than 0 h | 0 of 118 | 0.0× | 1 |
| lower at 24 h than 0 h | 13 of 82 | 8.2× | 4.1e-09 |

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `16h_vs_0h`.
