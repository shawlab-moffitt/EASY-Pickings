# EASY-Pickings

**A Living Repository of Computationally Derived Gene Sets**

Gene sets with their meaning attached, for people and for AI agents. Every set comes from reanalyzed public data and has a card that says what it shows, what else could cause it, what it can't tell you and how strong the evidence is.

<!-- counts:start -->
**Version 0.3.** 2 studies, 16 mouse sets and 16 human sets. None of the interpretations have been reviewed yet.
<!-- counts:end -->

## Mouse and human

| | Mouse | Human |
|---|---|---|
| Gene set file | `mouse/EASY-Pickings.mouse.v0.3.gmt` | `human/EASY-Pickings.human.v0.3.gmt` |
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

1. Test every gene, with limma or DESeq2.
2. Keep genes with FDR below 5% and at least a 1.5-fold change. If more than 200 pass, keep the 200 largest changes. Fewer than 10: no set.
3. Fill in the evidence by script: strongest genes, Hallmark themes, similar sets from other studies, and a repeat where there is one.
4. Write the interpretation, marked `draft`.
5. A scientist reviews it and changes the status.

Reviewed facts (`facts/`) help to judge a set. They never decide which genes go into it.

## Sets held back

These are not in the gene set files:

- `EP-M-0007` and `EP-H-0007`, proteins higher without Raptor. They probably show B cells and mast cells or basophils in the samples, not an effect of losing Raptor.
- `EP-M-0015`, proteins that only fall after 8 h. It is small, mixed and holds antibody genes.

The cards are in `held_back/` so that nobody has to find this out twice.

## Add a study

1. Analyze the data in [EASY-Highlite](https://shawlab-moffitt.github.io/EASY-Highlite/) and open the tab **Add to EASY-Pickings**.
2. Then either
   - **review in a Google Sheet:** choose "Send to the staging sheet". In the sheet, correct the texts of each set and set its status to `Accept`, `Hold` or `Reject`; or
   - **use a file:** save the study file and put it in `new_studies/`, as it is.
3. Double-click `update.command` (Mac), or run `python3 update.py`. It needs Python 3.9 or later and nothing else.
4. Look at the changes in GitHub Desktop, then commit and push.

The update checks the study, gives its sets the next free numbers, rebuilds the mouse and human files, cards, exports and this page, raises the version and empties `new_studies/`. If something is wrong, it says what and changes nothing. `python3 update.py --check` only looks.

### The staging sheet

- **Connect it once.** The steps are in EASY-Highlite, under **Connect the sheet**. Then double-click `connect_staging.command` here (or run `python3 update.py --connect`) and give it the address and key.
- **What the update takes:** only sets with the status `Accept`, with their texts as they are in the sheet. Gene lists and numbers always come from the study file, which is stored in a hidden tab and checked against its checksum. Changing a gene list or name in the sheet has no effect or stops the update.
- **Afterwards** the sets read `In library`, with their number. Sets on hold can be accepted later and join the same study.
- **The key** is in `.staging.json` on your computer. Git leaves that file out. Never add it: this repository is public.

### Rules of the update

- **One rule for all:** the update applies the rule above to the full table of tested genes. The cutoffs used on screen don't matter.
- **Both species:** a study is used in the species it was measured in, and converted for the other. Those names end in `_FROM_MOUSE` or `_FROM_HUMAN`.
- **Second comparison from the same paper:** save it under the same study name, and it joins that study.
- **Published sets don't change.** The update stops if an old set would get other genes. To replace one on purpose, raise its study's `version` in `study.json`.
- **To edit a card,** change its text in `studies/<study>/study.json` and run the update again.
- **Public data only.** This repository is public, and every tested gene goes with the study.

`studies/STUDY_TEMPLATE.json` shows the format, for studies made without EASY-Highlite. `scripts/1_analyze.R` repeats the statistics of the first study. `python scripts/5_plot_times.py <study>` draws a time course and needs matplotlib.

## Limits

- The first study is one paper from one lab, with two replicates per group. Each card gives its own numbers.
- RNA and protein can disagree. Each card says which was measured.
- The time patterns rest on 4 time points and have not been repeated. A gene near the 1.5-fold cutoff could fall into a neighboring pattern.

## Studies

<!-- studies:start -->
| Study | Measured | Sets | Source |
|---|---|---|---|
| `tan2017` | protein, mouse: T cell activation | 14 | Tan H, Yang K, Li Y, et al. Immunity 2017, PMID 28285833 |
| `shaw2021` | RNA, human: USP7 in T-ALL | 2 | Shaw TI, Dong L, Tian L, et al. Sci Rep 2021, PMID 33664368 |
<!-- studies:end -->

## Sources

- Tan 2017, T cell proteome: PMID 28285833, https://doi.org/10.1016/j.immuni.2017.02.010
- limma: PMID 25605792, https://doi.org/10.1093/nar/gkv007
- HCOP, the mouse to human matches, through the R package babelgene: PMID 16951416, https://doi.org/10.1093/bib/bbl030
- MSigDB Hallmark sets (v2024.1, CC BY 4.0): PMID 26771021, https://doi.org/10.1016/j.cels.2015.12.004
- Human CD4 T cell activation, GSE17974, used through MSigDB C7 (CC BY 4.0): PMID 20620947, https://doi.org/10.1016/j.immuni.2010.06.011
