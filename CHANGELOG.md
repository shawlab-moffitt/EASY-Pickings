# Changes

## 0.3, 2027-01-01

- Added `shaw2021`: 2 human sets from Shaw TI, Dong L, Tian L, et al. Sci Rep 2021, PMID 33664368.

## New tools, 2027-01-01

- Added a staging sheet: gene sets from EASY-Highlite can wait in a Google Sheet for review, and `update.py` takes the accepted ones. Connect it with `connect_staging.command`.

## New tools, 2026-12-31

- Added `new_studies/` and `update.py`: put in a study file from EASY-Highlite and rebuild everything with one command.
- Studies measured in human cells can be added, and are converted to mouse.
- The gene match table now covers all mouse genes. Matches used before have not changed.

## 0.2 (draft)

- Added sets that follow the course of each gene over time, with names such as `TIME_0hr_2hrNC_8hrUP_16hrUP`: 8 mouse sets and 8 human sets. One mouse set held back.
- Added `studies/tan2017/results/time_patterns.csv` with the course of every gene.
- The 12 sets of version 0.1 have not changed.

## 0.1 (draft)

- First study: Tan 2017, T cell activation proteome (PMID 28285833).
- 6 mouse sets and 6 human sets converted from mouse. One pair of sets held back.
- Interpretations not reviewed yet.
- Added `exports/` and `R/`: files and functions for R, EASY, PATH-SURVEYOR and EASY-Highlite. The gene sets are the same.
