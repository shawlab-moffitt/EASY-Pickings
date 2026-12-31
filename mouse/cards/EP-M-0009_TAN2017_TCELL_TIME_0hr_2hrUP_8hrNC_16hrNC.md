# TAN2017_TCELL_TIME_0hr_2hrUP_8hrNC_16hrNC

**EP-M-0009 v1 | mouse | draft**

## What it is

- **Kind of set:** Change over time
- **Question:** Which proteins rise within 2 hours of T cell activation and stay up?
- **Cells:** Naive T cells from mice, activated in culture with anti-CD3 and anti-CD28 antibodies
- **Compared:** each time point with the one before it
- **Measured:** protein, by TMT mass spectrometry, 2 biological replicates per group
- **Pattern:** Rises by 2 h, then stays level
- **Genes:** 21 of 21 that follow this course
- **Rule:** Each step is UP or DN at 1.5-fold or more with FDR below 5%, NC below 1.5-fold. Genes with an unclear step are left out; the 200 largest changes are kept
- **Typical course** (median fold change from 0hr): 2hr 2.1×, 8hr 1.9×, 16hr 2.0×

## What it means (draft)

An early response that lasts. TNF/NF-kB signaling is the clearest theme (FOS, JUNB, DUSP2, NFKBID, TNF).

**What else could cause it:** Any fast stimulus or stress can switch on many of these genes.

**What it can't tell you:** Whether the protein is still being made at 16 h or is only slow to break down.

**What would confirm it:** Measure RNA at the same time points. RNA that has already fallen would point to a stable protein.

## Evidence

**Strongest genes, with fold change from the start at each time point:** Bcl2a1c (2.9 → 4.1 → 3.1), Dusp2 (2.8 → 4.0 → 3.1), Zfp36 (3.5 → 2.6 → 1.8), Tgoln2 (2.8 → 2.5 → 3.2), Tgoln1 (2.5 → 2.4 → 3.0), Fos (2.3 → 2.9 → 2.1), Nfkbid (1.9 → 2.7 → 2.3), Bcl2a1b (2.1 → 2.7 → 2.4), Junb (2.1 → 2.5 → 2.3), Tob2 (2.5 → 1.9 → 2.2), Neil3 (2.0 → 1.6 → 2.4), Tnf (2.3 → 1.9 → 1.6)

**Repeat:** The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the 14 genes also measured there, 13 (93%) end up on the same side of their starting level at 16 h.

**Known themes (Hallmark sets, against the measured genes):**

| Hallmark set | Shared genes | Times expected | FDR |
|---|---|---|---|
| TNFA signaling via NFKB | 7 of 97 | 28.3× | 1e-07 |
| Estrogen response late | 3 of 76 | 15.5× | 0.02 |
| p53 pathway | 3 of 98 | 12.0× | 0.03 |
| Hypoxia | 3 of 103 | 11.4× | 0.03 |
| IL6 JAK STAT3 signaling | 2 of 38 | 20.6× | 0.04 |

## How to use it

- Use the measured genes as the background: `mouse/background/tan2017_experiment1.txt` (8,239 genes). Using the whole genome makes results look stronger than they are.
- A gene missing from this set may simply not have been measured. Check the background file first.
- TMT makes fold changes look smaller than they are, so compare ranks more than sizes.

## Source

Tan H, Yang K, Li Y, et al. Immunity 2017. PMID 28285833. https://doi.org/10.1016/j.immuni.2017.02.010. Data S6 of the paper (protein intensities).

The course of every gene: `studies/tan2017/results/time_patterns.csv`.
