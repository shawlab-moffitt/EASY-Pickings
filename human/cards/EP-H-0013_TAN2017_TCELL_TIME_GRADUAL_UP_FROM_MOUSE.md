# TAN2017_TCELL_TIME_GRADUAL_UP_FROM_MOUSE

**EP-H-0013 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0013.

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins rise slowly and steadily during T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Rises slowly: no single step reaches 1.5-fold, but the total change by 16 h does
- **Genes:** 185 (from 200 mouse genes; 15 lost in conversion)
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 1.0×, 8hr 1.4×, 16hr 1.9×

## What it means (draft)

Slow build-up of the cell's machinery. MYC targets are the clearest theme, and protein folding (unfolded protein response) also shows in the full list.

**What else could cause it:** General cell growth, which raises many proteins a little.

**What it can't tell you:** Which event started the rise. Changes this small are easily missed or created by differences between samples.

**What would confirm it:** Check the same genes in a second time course with more replicates.

## Evidence

**Strongest genes, with fold change from the start at each time point:** LRP10 (1.3 → 1.9 → 2.8), RRP1 (1.2 → 1.8 → 2.6), CCDC85C (1.1 → 1.7 → 2.5), FSIP2 (1.2 → 1.7 → 2.4), IRF1 (1.4 → 2.1 → 2.4), LTA (1.3 → 1.7 → 2.3), USE1 (1.1 → 1.6 → 2.3), TNIP2 (1.2 → 1.6 → 2.2), TGS1 (1.1 → 1.6 → 2.2), FOXP4 (1.0 → 1.5 → 2.2), CTNNA1 (0.9 → 1.4 → 2.1), CDV3 (0.9 → 1.3 → 1.9)

**Genes from the reviewed facts:** ORAI1 (1.2 → 1.7 → 2.2)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 184 genes also measured there, 177 (96%) end up on the same side of their starting level at 16 h.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| MYC targets V2 | 8 of 55 | 5.8× | 0.003 |

**Themes in the full list of 659 genes that passed:** MYC targets V2 (18 of 55, FDR 8e-06), MYC targets V1 (37 of 192, FDR 1e-05), MTORC1 signaling (25 of 154, FDR 1e-02), Unfolded protein response (17 of 90, FDR 1e-02)

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
