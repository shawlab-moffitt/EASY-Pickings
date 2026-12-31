# TAN2017_TCELL_TIME_0hr_2hrNC_8hrUP_16hrNC

**EP-M-0010 v1 | mouse | draft**

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins rise between 2 and 8 hours of T cell activation and then level off?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Level at 2 h, rises by 8 h, then stays level
- **Genes:** 190 of 190 that follow this course
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 1.0×, 8hr 1.7×, 16hr 2.2×

## What it means (draft)

The second wave of activation. TNF/NF-kB and inflammatory response genes lead, with the cell cycle starters CCND1 and CCND2, and PD-L1 (CD274).

**What else could cause it:** Cytokines released by the first activated cells, such as interferon gamma, can raise some of these genes in neighboring cells.

**What it can't tell you:** Whether the T cell receptor or a released cytokine caused the rise.

**What would confirm it:** Block cytokine signaling, or look at single cells, to separate the two.

## Evidence

**Strongest genes, with fold change from the start at each time point:** Mfsd2a (1.1 → 5.3 → 7.0), Ccnd2 (1.3 → 6.7 → 5.4), Slamf1 (1.2 → 3.9 → 5.6), Gbp2b (1.4 → 5.5 → 5.5), Ccnd1 (1.3 → 5.5 → 3.9), Irf8 (1.1 → 3.7 → 5.4), Zmynd19 (0.9 → 2.9 → 4.2), Kdm6b (1.3 → 4.6 → 3.4), Cd274 (1.2 → 3.5 → 4.4), Slfn2 (0.8 → 2.4 → 3.6), B4galt5 (1.0 → 2.9 → 4.1), Hmgcr (1.2 → 2.9 → 4.1)

**Genes from the reviewed facts:** Cd274 (1.2 → 3.5 → 4.4)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 165 genes also measured there, 157 (95%) end up on the same side of their starting level at 16 h.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| TNFA signaling via NFKB | 17 of 97 | 7.6× | 3e-09 |
| Inflammatory response | 12 of 67 | 7.8× | 8e-07 |
| Interferon gamma response | 11 of 127 | 3.8× | 0.003 |
| p53 pathway | 8 of 98 | 3.5× | 0.02 |
| MTORC1 signaling | 10 of 155 | 2.8× | 0.03 |
| G2M checkpoint | 9 of 131 | 3.0× | 0.03 |

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment1.txt` (8,239 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
