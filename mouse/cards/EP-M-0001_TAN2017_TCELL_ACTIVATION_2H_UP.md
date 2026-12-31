# TAN2017_TCELL_ACTIVATION_2H_UP

**EP-M-0001 v1 | mouse | draft**

## What it is

- **Kind of set:** Response to a stimulus (early)
- **Question:** Which proteins rise in the first 2 hours of T cell activation?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** cells activated for 2 h with resting cells (0 h)
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Direction:** higher in cells activated for 2 h than in resting cells (0 h)
- **Genes:** 31 of 31 that passed
- **Rule:** FDR below 5% and at least 1.5-fold; the 200 largest changes are kept

## What it means (draft)

An early response to stimulation: immediate early transcription factors and their quick targets. TNF/NF-kB signaling is the clearest theme.

**What else could cause it:** Any fast stress or stimulus can switch on many of the same genes, including warming, handling or separating cells.

**What it can't tell you:** Whether the cells went on to divide or work as effector cells. Whether the signal came from the T cell receptor in particular.

**What would confirm it:** Look for CD25 at a later time point, and compare with unstimulated cells handled in the same way.

## Evidence

**Strongest genes:** Nr4a1 (5.6×), Zfp36 (3.5×), Cd40lg (2.9×), Bcl2a1c (2.9×), Tgoln2 (2.8×), Tagap (2.8×), Btg2 (2.8×), Dusp2 (2.8×), Zfp36l1 (2.5×), Tgoln1 (2.5×), Tob2 (2.4×), Atf3 (2.4×)

**Genes from the reviewed facts:** Myc (2.0×), Cd69 (1.9×), Il2 (1.7×)

**Repeat:** 21 of the 22 genes also measured in the paper's second experiment passed the same rule there at 16 h (95%; 23% of all shared genes did). That experiment has only a 16 h time point, so this shows whether the change lasts. Same lab and paper, so not an independent repeat.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| TNFA signaling via NFKB | 15 of 97 | 41.1× | 5e-20 |
| p53 pathway | 6 of 98 | 16.3× | 3e-05 |
| Apoptosis | 5 of 98 | 13.6× | 0.0004 |
| Hypoxia | 5 of 103 | 12.9× | 0.0004 |
| UV response up | 5 of 104 | 12.8× | 0.0004 |
| KRAS signaling DN | 3 of 40 | 19.9× | 0.004 |

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment1.txt` (8,239 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

Every tested gene: `studies/tan2017/results/all_comparisons.csv`, comparison `2h_vs_0h`.
