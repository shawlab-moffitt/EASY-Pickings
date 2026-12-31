# TAN2017_TCELL_TIME_0hr_2hrNC_8hrNC_16hrUP

**EP-M-0012 v1 | mouse | draft**

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins only rise after 8 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Level until 8 h, then rises by 16 h
- **Genes:** 200 of 338 that follow this course
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 1.0×, 8hr 1.3×, 16hr 2.4×

## What it means (draft)

Late changes as cells prepare to divide. In the full list, E2F targets are the clearest theme (DNA copying), and several histones and ribosomal proteins rise.

**What else could cause it:** Any cell that starts to divide shows much of this set, so a match does not point to T cells or to activation by itself.

**What it can't tell you:** Whether the cells have divided yet.

**What would confirm it:** Measure DNA copying or cell division directly.

## Evidence

**Strongest genes, with fold change from the start at each time point:** Crabp1 (1.0 → 1.5 → 7.1), Pros1 (1.0 → 1.5 → 5.4), Rpf2 (1.1 → 1.5 → 4.8), Lag3 (1.1 → 1.3 → 4.6), Rpl26 (1.3 → 1.8 → 4.3), Utp11l (1.2 → 1.2 → 4.2), Rpl34 (1.1 → 1.6 → 4.1), Rpl28 (1.2 → 1.7 → 4.0), Orc6 (0.8 → 1.2 → 3.4), Hist1h1a (1.2 → 1.7 → 3.9), Hist1h1e (1.3 → 1.8 → 3.8), Hist1h1d (1.3 → 1.8 → 3.8)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 188 genes also measured there, 176 (94%) end up on the same side of their starting level at 16 h.

**Known themes:** no Hallmark set passed FDR 5%.

**Themes in the full list of 338 genes that passed:** E2F targets (19 of 152, FDR 7e-04), MYC targets V2 (9 of 56, FDR 1e-02), MYC targets V1 (17 of 184, FDR 2e-02)

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment1.txt` (8,239 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
