# Match every mouse gene to its human gene, for sets measured in one species and used in the other.
# Run from the repository's top folder, only to refresh the table:  Rscript scripts/0_gene_matches.R
# Needs: babelgene. The rule: the human gene that most databases agree on, at least 3 of them, no ties.
# Genes already in the table keep their match, so that published sets do not change.

library(babelgene)
file <- "reference/mouse_to_human.csv"
old <- read.csv(file, colClasses = c("character", "character", "integer", "character"))
o <- babelgene:::orthologs_df
o <- o[o$taxon_id == 10090 & !is.na(o$symbol) & o$symbol != "" & !is.na(o$human_symbol) & o$human_symbol != "", ]
o <- unique(o[!o$symbol %in% old$mouse, c("symbol", "human_symbol", "support_n")])
new <- do.call(rbind, lapply(split(o, o$symbol), function(q) {
  top <- max(q$support_n); h <- sort(unique(q$human_symbol[q$support_n == top]))
  ok <- top >= 3 && length(h) == 1
  data.frame(mouse = q$symbol[1], human = if (ok) h else "", databases = top,
             note = if (top < 3) "fewer than 3 databases agree" else if (length(h) > 1) paste("tie:", paste(head(h, 6), collapse = "/")) else "")
}))
map <- rbind(old, new)
map <- map[order(map$mouse, method = "radix"), ]
write.csv(map, file, row.names = FALSE, quote = TRUE)
cat(nrow(old), "matches kept;", nrow(new), "genes added;", sum(map$human != ""), "of", nrow(map), "have a human gene\n")

