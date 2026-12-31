# TAN2017_TCELL_TIME_RISE_THEN_FALL_FROM_MOUSE

**EP-H-0008 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0008.

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins rise and then fall within 16 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Rises early, then falls again by 16 h (any pattern with UP followed by DN)
- **Genes:** 11 (from 12 mouse genes; 1 lost in conversion)
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 2.4×, 8hr 3.2×, 16hr 2.0×

## What it means (draft)

A short-lived early response. It is led by transcription factors that switch on fast and are then switched down (ATF3, NR4A1, FOSL2, ETS2), together with CD40LG. Most are still above their starting level at 16 h.

**What else could cause it:** Handling, warming or stress can cause a brief rise in many of the same genes.

**What it can't tell you:** When exactly each protein peaks: the study has nothing between 2 and 8 h, or between 8 and 16 h. The set is small, so a few genes can decide a result.

**What would confirm it:** Measure more early time points, and compare with unstimulated cells handled in the same way.

## Evidence

**Strongest genes, with fold change from the start at each time point:** ATF3 (2.4 → 8.5 → 5.5), ZFP36L1 (2.5 → 7.2 → 3.2), CD40LG (2.9 → 6.1 → 3.4), FOSL2 (2.3 → 5.8 → 3.8), NR4A1 (5.6 → 3.3 → 2.1), TAGAP (2.8 → 5.1 → 3.0), ETS2 (2.3 → 3.1 → 1.4), BTG2 (2.8 → 1.1 → 1.0), NR4A2 (2.2 → 2.1 → 1.4), TFAP2D (2.1 → 1.1 → 1.1), TMEM254 (1.7 → 1.1 → 1.0)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 7 genes also measured there, 6 (86%) end up on the same side of their starting level at 16 h.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| TNFA signaling via NFKB | 6 of 98 | 41.4× | 1e-07 |
| KRAS signaling DN | 3 of 42 | 48.3× | 0.0007 |
| p53 pathway | 3 of 97 | 20.9× | 0.005 |
| UV response up | 3 of 107 | 19.0× | 0.005 |

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
