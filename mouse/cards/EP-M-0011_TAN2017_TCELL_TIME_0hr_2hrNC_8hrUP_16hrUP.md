# TAN2017_TCELL_TIME_0hr_2hrNC_8hrUP_16hrUP

**EP-M-0011 v1 | mouse | draft**

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins keep rising from 2 to 16 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Level at 2 h, rises by 8 h and keeps rising to 16 h
- **Genes:** 183 of 183 that follow this course
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 1.0×, 8hr 1.7×, 16hr 3.4×

## What it means (draft)

The growth program. MYC targets and IL-2/STAT5 signaling lead, as cells build up the machinery to grow. PD-1 follows this course as well.

**What else could cause it:** Other fast-growing cells, including tumor cells, share the MYC part of this set.

**What it can't tell you:** Where the rise ends: the study stops at 16 h. PD-1 is here because of activation; that is not evidence of exhaustion.

**What would confirm it:** Look at later time points, and check for cell division with E2F targets.

## Evidence

**Strongest genes, with fold change from the start at each time point:** Spry1 (1.0 → 7.1 → 13.4), Fosl1 (1.1 → 3.6 → 11.2), Tnfsf8 (1.0 → 6.3 → 10.6), Crabp2 (1.1 → 1.8 → 9.9), Odc1 (1.0 → 4.5 → 9.7), Lyar (0.9 → 2.4 → 7.8), Amd1 (1.0 → 4.2 → 8.5), Gm14214 (0.8 → 1.7 → 6.6), Irf4 (1.2 → 5.3 → 8.1), Gm4877 (0.9 → 2.2 → 7.5), Pdcd1 (1.2 → 4.7 → 8.0), Psmb5 (1.0 → 2.7 → 7.9)

**Genes from the reviewed facts:** Pdcd1 (1.2 → 4.7 → 8.0), Hk2 (1.0 → 1.7 → 2.7)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 174 genes also measured there, 171 (98%) end up on the same side of their starting level at 16 h.

**Similar sets from other studies:**

| Set | Shared genes | Times expected | P |
|---|---|---|---|
| SHAW2021_USP7DOWN_VS_USP7WT_UP_FROM_HUMAN (EP-M-0017) | 20 of 112 | 8.0× | 2.9e-13 |

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| MYC targets V2 | 12 of 56 | 9.6× | 1e-07 |
| IL2 STAT5 signaling | 11 of 104 | 4.8× | 0.0004 |
| MYC targets V1 | 12 of 184 | 2.9× | 0.01 |

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment1.txt` (8,239 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
