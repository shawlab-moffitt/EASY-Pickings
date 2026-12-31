# TAN2017_TCELL_TIME_0hr_2hrNC_8hrNC_16hrDN

**EP-M-0015 v1 | mouse | draft**

> **Held back. Not in the gene set file.** Too small and too mixed to interpret. Only 17 genes follow this course, 3 of them are antibody genes from B cells, and no Hallmark set explains the list.

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins only fall after 8 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Level until 8 h, then falls by 16 h
- **Genes:** 17 of 17 that follow this course
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 1.0×, 8hr 0.8×, 16hr 0.5×

## What it means (draft)

Do not use as a T cell activation signature.

**What else could cause it:** Other cell types dying during culture may explain part of it: antibody genes are in this small set.

**What it can't tell you:** Whether the fall happens inside T cells.

**What would confirm it:** Check the genes in single-cell data or in more strictly purified T cells.

## Evidence

**Strongest genes, with fold change from the start at each time point:** Ppcdc (0.7 → 0.6 → 0.3), Slc9a9 (1.1 → 0.8 → 0.4), Gm4955 (0.9 → 0.7 → 0.4), Pydc3 (0.9 → 0.7 → 0.5), Igj (1.2 → 0.9 → 0.6), Pydc4 (0.9 → 0.8 → 0.5), Arr3 (0.9 → 0.8 → 0.5), Gpx1 (0.9 → 0.7 → 0.5), Sema4a (0.9 → 0.8 → 0.5), Ighv1-53 (1.2 → 0.9 → 0.6), H2-M3 (1.3 → 1.0 → 0.6), AB124611 (1.0 → 0.8 → 0.5)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 11 genes also measured there, 11 (100%) end up on the same side of their starting level at 16 h.

**Known themes:** no Hallmark set passed FDR 5%.

## How to use it

Don't use this set to interpret data.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
