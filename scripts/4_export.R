# Step 4. Save the gene sets as R lists for EASY, PATH-SURVEYOR and other R tools.
# Run from the repository's top folder:  Rscript scripts/4_export.R
# Needs only base R. Run it after scripts/2_build.py, which clears the exports folder.

for (sp in c("mouse", "human")) {
  x <- read.delim(sprintf("exports/EASY-Pickings.%s.tsv", sp), quote = "", colClasses = "character")
  gs <- split(x$gene, factor(x$term, levels = unique(x$term)))
  gs <- lapply(gs, as.character)
  save(gs, file = sprintf("exports/EASY-Pickings.%s.RData", sp), version = 2)   # one named list, as both apps expect
  stopifnot(identical(unname(unlist(gs)), x$gene), !anyDuplicated(names(gs)))
  cat(sp, ":", length(gs), "sets\n")
}
