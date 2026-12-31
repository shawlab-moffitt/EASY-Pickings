# TAN2017_TCELL_TIME_GRADUAL_DN_FROM_MOUSE

**EP-H-0016 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0016.

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins fall slowly and steadily during T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Falls slowly: no single step reaches 1.5-fold, but the total change by 16 h does
- **Genes:** 110 (from 133 mouse genes; 23 lost in conversion)
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 1.0×, 8hr 0.8×, 16hr 0.6×

## What it means (draft)

Mostly slow loss of proteins from the resting state (such as TXK and MXD4). No Hallmark set explains the list.

**What else could cause it:** Loss of other cells or leftover serum during culture explains part of it: 12 of the 133 mouse genes are antibody genes, and neutrophil and blood proteins are here too (NGP, LTF, TTR).

**What it can't tell you:** Whether each fall happens inside T cells.

**What would confirm it:** Check the genes in single-cell data or in more strictly purified T cells.

## Evidence

**Strongest genes, with fold change from the start at each time point:** GLMP (0.8 → 0.6 → 0.4), MASP1 (0.8 → 0.6 → 0.4), TTR (0.7 → 0.5 → 0.5), LTF (0.8 → 0.7 → 0.5), TCP11L2 (0.8 → 0.6 → 0.5), PHF11 (1.1 → 0.8 → 0.5), MXD4 (0.8 → 0.5 → 0.6), PLEKHG3 (1.1 → 0.8 → 0.6), TXK (0.9 → 0.8 → 0.5), EPSTI1 (1.0 → 0.7 → 0.5), GLUL (0.9 → 0.7 → 0.5), FAM78A (0.9 → 0.7 → 0.5)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 96 genes also measured there, 93 (97%) end up on the same side of their starting level at 16 h.

**Known themes:** no Hallmark set passed FDR 5%.

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
