# TAN2017_TCELL_ACTIVATION_8H_DN

**EP-M-0003 v1 | mouse | draft**

## What it is

- **Kind of set:** Response to a stimulus (middle)
- **Question:** Which proteins are lower after 8 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 8 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** lower in cells activated for 8 h than in resting cells (0 h)
- **Genes:** 46 of 46 that passed
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

Loss of the resting state. The set includes KLF2, SELL (CD62L) and S1PR1, which control T cell movement through lymph nodes.

**What else could cause it:** A different mix of cells: fewer naive T cells in a sample would also lower these genes. CD62L can be shed from the cell surface.

**What it can't tell you:** Whether falling KLF2 causes activation or only marks a change in movement. That is debated.

**What would confirm it:** Check that CD25 and CD69 rise in the same samples, and count naive and memory T cells.

## Evidence

**Strongest genes:** Dapl1 (0.32×), Txnip (0.32×), F2rl1 (0.33×), Rgs2 (0.33×), Pik3ip1 (0.35×), Pdcd4 (0.38×), Art2a (0.39×), Cytip (0.41×), S1pr1 (0.44×), Clu (0.47×), Fam101b (0.49×), Ca1 (0.49×)

**Genes from the reviewed facts:** S1pr1 (0.44×), Klf2 (0.51×), Sell (0.55×)

**Repeat:** 29 of the 36 genes also measured in the paper's second experiment passed the same rule there at 16 h (81%; 8% of all shared genes did). That experiment has only a 16 h time point, so this shows whether the change lasts. Same lab and paper, so not an independent repeat.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| Apoptosis | 5 of 98 | 9.1× | 0.01 |

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment1.txt` (8,239 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `8h_vs_0h`.
