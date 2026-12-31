# TAN2017_TCELL_ACTIVATION_16H_DN

**EP-M-0005 v1 | mouse | draft**

## What it is

- **Kind of set:** Response to a stimulus (late)
- **Question:** Which proteins are lower after 16 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 16 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** lower in cells activated for 16 h than in resting cells (0 h)
- **Genes:** 180 of 180 that passed
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Loss of the resting, naive-like state. Hallmark sets explain little of this list, so describe it by its own genes (KLF2, S1PR1, IL7R, SELL, PDCD4).

**What else could cause it:** Fewer naive T cells in the sample. Loss of a small number of other cell types during culture can also lower proteins.

**What it can't tell you:** Whether each protein is made less, broken down faster, or diluted as cells grow.

**What would confirm it:** Check that set 4 goes up in the same samples, and count naive and memory T cells.

## Evidence

**Strongest genes:** F2rl1 (0.22×), Dapl1 (0.23×), Fam101b (0.23×), Art2a (0.24×), Pik3ip1 (0.26×), Txnip (0.26×), Pdcd4 (0.30×), Ppcdc (0.31×), Zfp831 (0.32×), Cdkn1b (0.34×), Pcnxl2 (0.35×), Clu (0.36×)

**Genes from the reviewed facts:** S1pr1 (0.41×), Sell (0.51×), Klf2 (0.60×)

**Repeat:** 100 of the 133 genes also measured in the paper's second experiment passed the same rule there at 16 h (75%; 8% of all shared genes did). Same lab and paper, so not an independent repeat.

**Known themes:** no Hallmark set passed FDR 5%.

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment1.txt` (8,239 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `16h_vs_0h`.
