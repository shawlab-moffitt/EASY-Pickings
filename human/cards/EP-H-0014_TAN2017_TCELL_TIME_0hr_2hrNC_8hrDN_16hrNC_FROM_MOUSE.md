# TAN2017_TCELL_TIME_0hr_2hrNC_8hrDN_16hrNC_FROM_MOUSE

**EP-H-0014 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0014.

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins fall between 2 and 8 hours of T cell activation and stay low?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Level at 2 h, falls by 8 h, then stays level
- **Genes:** 20 (from 23 mouse genes; 3 lost in conversion)
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 1.1×, 8hr 0.7×, 16hr 0.6×

## What it means (draft)

Loss of the resting state (S1PR1, CD96, DAPL1). No Hallmark set explains the list.

**What else could cause it:** A small loss of other cell types during culture: a few antibody genes are in this set.

**What it can't tell you:** Whether each protein is made less or broken down faster.

**What would confirm it:** Check that CD25 and CD69 rise in the same samples.

## Evidence

**Strongest genes, with fold change from the start at each time point:** DAPL1 (0.7 → 0.3 → 0.2), CA1 (1.3 → 0.5 → 0.4), RGS2 (0.8 → 0.3 → 0.5), CLU (1.0 → 0.5 → 0.4), S1PR1 (0.8 → 0.4 → 0.4), CD96 (0.9 → 0.5 → 0.4), SLC28A1 (1.2 → 0.8 → 0.6), TMEM71 (1.0 → 0.7 → 0.5), IGHV3-72 (1.2 → 0.7 → 0.6), EPX (1.2 → 0.8 → 0.6), ETS1 (0.8 → 0.6 → 0.5), C12orf57 (1.1 → 0.7 → 0.6)

**Genes from the reviewed facts:** S1PR1 (0.8 → 0.4 → 0.4)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 20 genes also measured there, 17 (85%) end up on the same side of their starting level at 16 h.

**Known themes:** no Hallmark set passed FDR 5%.

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
