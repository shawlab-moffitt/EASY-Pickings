# TAN2017_TCELL_ACTIVATION_2H_UP_FROM_MOUSE

**EP-H-0001 v1 | human | draft**

> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: EP-M-0001.

## What it is

- **Kind of set:** Response to a stimulus (early)
- **Question:** Which proteins rise in the first 2 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 2 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** higher in cells activated for 2 h than in resting cells (0 h)
- **Genes:** 27 (from 31 mouse genes; 4 lost in conversion)
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

An early response to stimulation: immediate early transcription factors and their quick targets. TNF/NF-kB signaling is the clearest theme.

**What else could cause it:** Any fast stress or stimulus can switch on many of the same genes, including warming, handling or separating cells.

**What it can't tell you:** Whether the cells went on to divide or work as effector cells. Whether the signal came from the T cell receptor in particular.

**What would confirm it:** Look for CD25 at a later time point, and compare with unstimulated cells handled in the same way.

## Evidence

**Strongest genes:** NR4A1 (5.6×), ZFP36 (3.5×), CD40LG (2.9×), BCL2A1 (2.9×), TAGAP (2.8×), BTG2 (2.8×), DUSP2 (2.8×), ZFP36L1 (2.5×), TGOLN2 (2.5×), TOB2 (2.4×), ATF3 (2.4×), FOSL2 (2.3×)

**Genes from the reviewed facts:** MYC (2.0×), CD69 (1.9×), IL2 (1.7×)

**Repeat:** 21 of the 22 genes also measured in the paper's second experiment passed the same rule there at 16 h (95%; 23% of all shared genes did). That experiment has only a 16 h time point, so this shows whether the change lasts. Same lab and paper, so not an independent repeat.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| TNFA signaling via NFKB | 16 of 98 | 45.0× | 1e-22 |
| p53 pathway | 6 of 97 | 17.0× | 3e-05 |
| Apoptosis | 5 of 98 | 14.1× | 0.0003 |
| Hypoxia | 5 of 104 | 13.2× | 0.0003 |
| UV response up | 5 of 107 | 12.9× | 0.0003 |
| KRAS signaling DN | 3 of 42 | 19.7× | 0.004 |

**Independent human check:** Unclear. At 2 h the set overlaps human genes that rise and human genes that fall, with only a few shared genes each way. By 12 and 24 h it matches genes that fall, which fits a brief early response.

Compared with RNA from human CD4 T cells activated in culture (GSE17974, PMID 20620947, sets from MSigDB C7).

| Human RNA set | Shared genes | Times expected | P |
|---|---|---|---|
| higher at 2 h than 0 h | 4 of 113 | 9.7× | 0.00068 |
| lower at 2 h than 0 h | 3 of 101 | 8.2× | 0.0056 |
| higher at 6 h than 0 h | 1 of 151 | 1.8× | 0.43 |
| lower at 6 h than 0 h | 2 of 84 | 6.6× | 0.037 |
| higher at 12 h than 0 h | 1 of 139 | 2.0× | 0.4 |
| lower at 12 h than 0 h | 3 of 82 | 10.1× | 0.0031 |
| higher at 24 h than 0 h | 1 of 118 | 2.3× | 0.35 |
| lower at 24 h than 0 h | 5 of 82 | 16.8× | 9.6e-06 |

## How to use it

- Use the measured genes as the background: `human/background/tan2017_experiment1.txt` (7,436 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `2h_vs_0h`.
