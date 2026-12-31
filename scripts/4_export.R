# Optional check in R: the .RData files made by scripts/2_build.py hold the same sets as the .gmt files.
# Run from the repository's top folder:  Rscript scripts/4_export.R      Needs only base R.

for (sp in c("mouse", "human")) {
  e <- new.env()
  load(sprintf("exports/EASY-Pickings.%s.RData", sp), e)      # one named list called gs, as EASY and PATH-SURVEYOR expect
  p <- strsplit(readLines(sprintf("exports/EASY-Pickings.%s.gmt", sp)), "\t")
  stopifnot(identical(e$gs, setNames(lapply(p, `[`, -(1:2)), vapply(p, `[`, "", 1))))
  cat(sp, ":", length(e$gs), "sets, all the same\n")
}
