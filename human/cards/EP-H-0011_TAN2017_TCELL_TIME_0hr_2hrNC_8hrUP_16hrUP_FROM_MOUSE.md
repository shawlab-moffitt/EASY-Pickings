# TAN2017_TCELL_TIME_0hr_2hrNC_8hrUP_16hrUP_FROM_MOUSE

**EP-H-0011 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0011.

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins keep rising from 2 to 16 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Level at 2 h, rises by 8 h and keeps rising to 16 h
- **Genes:** 160 (from 183 mouse genes; 23 lost in conversion)
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 1.0×, 8hr 1.7×, 16hr 3.4×

## What it means (draft)

The growth program. MYC targets and IL-2/STAT5 signaling lead, as cells build up the machinery to grow. PD-1 follows this course as well.

**What else could cause it:** Other fast-growing cells, including tumor cells, share the MYC part of this set.

**What it can't tell you:** Where the rise ends: the study stops at 16 h. PD-1 is here because of activation; that is not evidence of exhaustion.

**What would confirm it:** Look at later time points, and check for cell division with E2F targets.

## Evidence

**Strongest genes, with fold change from the start at each time point:** SPRY1 (1.0 → 7.1 → 13.4), FOSL1 (1.1 → 3.6 → 11.2), TNFSF8 (1.0 → 6.3 → 10.6), CRABP2 (1.1 → 1.8 → 9.9), ODC1 (1.0 → 4.5 → 9.7), LYAR (0.9 → 2.4 → 7.8), AMD1 (1.0 → 4.2 → 8.5), IRF4 (1.2 → 5.3 → 8.1), PDCD1 (1.2 → 4.7 → 8.0), PSMB5 (1.0 → 2.7 → 7.9), RPL14 (1.0 → 1.9 → 7.1), HMGCS1 (1.1 → 2.6 → 7.1)

**Genes from the reviewed facts:** PDCD1 (1.2 → 4.7 → 8.0), HK2 (1.0 → 1.7 → 2.7)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 174 genes also measured there, 171 (98%) end up on the same side of their starting level at 16 h.

**Similar sets from other studies:**

| Set | Shared genes | Times expected | P |
|---|---|---|---|
| SHAW2021_USP7DOWN_VS_USP7WT_UP (EP-H-0017) | 20 of 113 | 8.0× | 3.1e-13 |

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| MYC targets V2 | 12 of 55 | 10.1× | 6e-08 |
| IL2 STAT5 signaling | 11 of 104 | 4.9× | 0.0003 |
| MYC targets V1 | 13 of 192 | 3.1× | 0.004 |
| E2F targets | 10 of 153 | 3.0× | 0.02 |
| Cholesterol homeostasis | 5 of 49 | 4.7× | 0.04 |
| MTORC1 signaling | 9 of 154 | 2.7× | 0.05 |

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
