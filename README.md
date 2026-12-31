# EASY-Pickings

**A Living Repository of Computationally Derived Gene Sets**

Gene sets with their meaning attached, for people and for AI agents. Every set comes from reanalyzed public data and has a card that says what it shows, what else could cause it, what it can't tell you and how strong the evidence is.

**Version 0.2, draft.** One study, 14 mouse sets and 14 human sets. The interpretations have not been reviewed yet.

## Mouse and human

| | Mouse | Human |
|---|---|---|
| Gene set file | `mouse/EASY-Pickings.mouse.v0.2.gmt` | `human/EASY-Pickings.human.v0.2.gmt` |
| Cards | `mouse/cards/` | `human/cards/` |
| Measured genes (background) | `mouse/background/` | `human/background/` |

Paired sets share a number: `EP-M-0004` and `EP-H-0004` are the same finding.

A human set whose name ends in `_FROM_MOUSE` was **measured in mouse** and converted to human gene names. Sets measured in human cells will not have that ending. Each mouse gene is matched to the human gene that most databases agree on; genes with a tie or fewer than 3 agreeing databases are left out (`reference/mouse_to_human.csv`).

## Sets that change over time

A time course gets two kinds of set. The first compares each time point with the start (`ACTIVATION_8H_UP`). The second, with `TIME` in the name, follows the **course** of each gene:

`TAN2017_TCELL_TIME_0hr_2hrNC_8hrUP_16hrUP`

Read it from left to right. Each label compares a time point with the one before it; `0hr` is the start and has no label.

| Label | Meaning |
|---|---|
| `UP` | Up at least 1.5-fold since the time point before, FDR below 5% |
| `DN` | Down at least 1.5-fold, FDR below 5% |
| `NC` | Changed less than 1.5-fold |
| `UN` | Unclear: at least 1.5-fold, but too variable to be sure. These genes are left out of the sets |

`NC` after `UP` means the gene **stayed** high, not that it went back down.

Two courses are named in words. `GRADUAL_UP` and `GRADUAL_DN` hold genes whose steps are each too small to count but whose total change is not. `RISE_THEN_FALL` joins every pattern with `UP` followed by `DN`, because each one alone has fewer than 10 genes.

![Course of the genes in each time set](studies/tan2017/results/time_patterns.png)

Thin lines are single genes, thick lines the median.

`studies/<study>/results/time_patterns.csv` has the course of every measured gene, including patterns too rare to make a set.

## Use it

- **R, EASY, PATH-SURVEYOR, EASY-Highlite or GSEA:** see the next section.
- **An AI agent:** give it `agent/instructions.md` and `agent/cards.json`.
- **A list of everything:** `index.csv`.

## Use it in R and in the apps

The files in `exports/` always keep the same names, so a script or an app can point to them once and get each new version. For a fixed version, use the numbered `.gmt` files or a release.

| Tool | File |
|---|---|
| EASY, "Gene Set Upload" | `exports/EASY-Pickings.human.RData` or `.mouse.RData` |
| PATH-SURVEYOR app and pipeline (human) | `exports/EASY-Pickings.human.gmt`, `.tsv` or `.RData` |
| PreRanked Hazard Ratio GSEA app | `exports/EASY-Pickings.human.gmt` |
| EASY-Highlite, "My .gmt file…" | `exports/EASY-Pickings.human.gmt` or `.mouse.gmt` |

In R, no package is needed to load the sets:

```r
source("https://raw.githubusercontent.com/shawlab-moffitt/EASY-Pickings/main/R/easy_pickings.R")
options(easy_pickings = "https://raw.githubusercontent.com/shawlab-moffitt/EASY-Pickings/main")  # or your local folder

sets <- ep_sets("human")

# GSEA: `ranks` is a named vector, such as t statistics
res <- fgsea::fgsea(sets, ranks, minSize = 5, maxSize = 500)

# Over-representation: always give the genes measured in your own data as the universe
ora <- clusterProfiler::enricher(my_genes, universe = measured_genes, TERM2GENE = ep_term2gene("human"))

# One score per sample
scores <- GSVA::gsva(GSVA::ssgseaParam(expression_matrix, sets))

# Add what each set means, what else could cause it and what it can't tell you
ep_explain(res)
```

### Make it a built-in choice in EASY or PATH-SURVEYOR

This adds "EASY-Pickings" to the gene set category menu. It writes new files ending in `_EP` and leaves the originals alone, then prints the two lines to change in `app.R`.

```
Rscript R/add_to_app.R human <app>/GeneSets/GeneSet_List_HS_20251024.RData <app>/GeneSets/GeneSet_Categories_HS_20251024.txt
```

Run it again after each new version. It replaces the older EASY-Pickings sets.

### Reading the scores

- `_UP` and `_DN` are separate sets. A high score for a `_DN` set of T cell activation means *resting* cells.
- For one activation score per sample, subtract the `_DN` score from the `_UP` score of the same comparison.
- In tumor or blood samples, a high score can also mean more T cells, not more active ones. Check a T cell marker score beside it, especially before linking it to survival.

## How a set is made

1. Test every gene with limma (`scripts/1_analyze.R`).
2. Keep genes with FDR below 5% and at least a 1.5-fold change. If more than 200 pass, keep the 200 largest changes. Fewer than 10: no set.
3. Fill in the evidence by script: strongest genes, repeat in a second experiment, Hallmark themes, and a check against human data.
4. Write the interpretation, marked `draft`.
5. A scientist reviews it and changes the status.

Reviewed facts (`facts/`) help to judge a set. They never decide which genes go into it.

## Sets held back

These are not in the gene set files:

- `EP-M-0007` and `EP-H-0007`, proteins higher without Raptor. They probably show B cells and mast cells or basophils in the samples, not an effect of losing Raptor.
- `EP-M-0015`, proteins that only fall after 8 h. It is small, mixed and holds antibody genes.

The cards are in `held_back/` so that nobody has to find this out twice.

## Add a study

1. Make a folder in `studies/` and copy `studies/STUDY_TEMPLATE.json` into it as `study.json`.
2. Save the test results as `results/all_comparisons.csv` with the same columns as `studies/tan2017`.
3. For a time course, add the `time_course` block from the template, and one set for each pattern with at least 10 genes. The first build writes `time_patterns.csv`, which shows the patterns that occur. This works best with 3 to 6 time points.
4. Give each set a new number. Never reuse or change an old number.
5. Run `python scripts/2_build.py`, `python scripts/3_check.py` and `Rscript scripts/4_export.R`, in that order. For a time course, `python scripts/5_plot_times.py <study>` draws the picture.

`scripts/1_analyze.R` and the "Repeat" text in `scripts/2_build.py` are written for the first study. They need small changes for the next one, including for data measured in human cells.

When a published set changes, raise its `version`. When the library changes, raise `VERSION` and add a line to `CHANGELOG.md`.

## Limits of version 0.2

- One paper, one lab, two replicates per group.
- Protein only. RNA and protein can disagree.
- Only T cell activation in culture with antibodies.
- The time patterns rest on 4 time points and have not been repeated. A gene near the 1.5-fold cutoff could fall into a neighboring pattern.

## Sources

- Tan 2017, T cell proteome: PMID 28285833, https://doi.org/10.1016/j.immuni.2017.02.010
- limma: PMID 25605792, https://doi.org/10.1093/nar/gkv007
- HCOP, the mouse to human matches, through the R package babelgene: PMID 16951416, https://doi.org/10.1093/bib/bbl030
- MSigDB Hallmark sets (v2024.1, CC BY 4.0): PMID 26771021, https://doi.org/10.1016/j.cels.2015.12.004
- Human CD4 T cell activation, GSE17974, used through MSigDB C7 (CC BY 4.0): PMID 20620947, https://doi.org/10.1016/j.immuni.2010.06.011
