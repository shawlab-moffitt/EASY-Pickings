# Step 1. Test each comparison of a study and match mouse genes to human genes.
# Run from the repository's top folder:  Rscript scripts/1_analyze.R
# Needs: limma, babelgene, HGNChelper

suppressMessages({library(limma); library(babelgene); library(HGNChelper)})

study <- "studies/tan2017"

# Read a table of protein intensities (columns: UniProt, Gene, then samples).
# Old gene names are updated, copies made of the same peptides are merged,
# and each gene keeps its most abundant protein.
read_study <- function(file) {
  d <- read.delim(file, check.names = FALSE, quote = "", comment.char = "")
  d <- d[!is.na(d$Gene) & d$Gene != "", ]
  s <- suppressWarnings(suppressMessages(checkGeneSymbols(d$Gene, species = "mouse", unmapped.as.na = FALSE)))
  one <- !grepl("///", s$Suggested.Symbol)                 # leave a name alone if it could be several genes
  new <- ifelse(one & !is.na(s$Suggested.Symbol), s$Suggested.Symbol, d$Gene)
  m <- log2(as.matrix(d[, -(1:2)]))
  # identical values in every sample mean the same peptides: keep one, preferring a gene with a human match
  key <- apply(d[, -(1:2)], 1, paste, collapse = "|")
  known <- new %in% orthologs(genes = unique(new), species = "mouse", human = FALSE, min_support = 3, top = FALSE)$symbol
  readable <- !grepl("^Gm[0-9]+$|Rik$", new)
  o <- order(-rowMeans(m), key, !known, !readable, new)
  d <- d[o, ]; m <- m[o, ]; new <- new[o]; key <- key[o]
  also <- vapply(split(new, key)[key], function(x) paste(unique(x), collapse = "/"), "")
  keep <- !duplicated(key) & !duplicated(new)
  # a gene can lose its first row as a copy, so choose copies first and then one row per gene
  k1 <- !duplicated(key); idx <- which(k1); idx <- idx[!duplicated(new[idx])]
  m <- m[idx, ]; rownames(m) <- new[idx]
  cat(basename(file), ":", nrow(d), "rows;", sum(new != d$Gene), "names updated;", sum(!k1), "copies merged;", nrow(m), "genes\n")
  list(m = m, uniprot = d$UniProt[idx], paper_name = d$Gene[idx], same_peptides = ifelse(grepl("/", also[idx]), also[idx], ""))
}

test <- function(X, group, contrasts, experiment) {
  g <- factor(group, levels = unique(group))
  D <- model.matrix(~ 0 + g); colnames(D) <- levels(g)
  f <- eBayes(contrasts.fit(lmFit(X$m, D), makeContrasts(contrasts = contrasts, levels = D)))
  do.call(rbind, lapply(seq_along(contrasts), function(i) {
    t <- topTable(f, coef = i, number = Inf, sort.by = "none")
    data.frame(comparison = names(contrasts)[i], experiment, gene = rownames(X$m), uniprot = X$uniprot,
               name_in_paper = X$paper_name, same_peptides_as = X$same_peptides,
               log2FC = signif(t$logFC, 5), mean_log2 = signif(t$AveExpr, 6), t = signif(t$t, 5),
               P = signif(t$P.Value, 4), FDR = signif(t$adj.P.Val, 4))
  }))
}

A <- read_study(file.path(study, "input/experiment1_time_course.txt"))
B <- read_study(file.path(study, "input/experiment2_raptor_knockout.txt"))
r <- rbind(
  test(A, paste0("h", sub("h_.$", "", colnames(A$m))),
       c("2h_vs_0h" = "h2-h0", "8h_vs_0h" = "h8-h0", "16h_vs_0h" = "h16-h0",
         "8h_vs_2h" = "h8-h2", "16h_vs_8h" = "h16-h8"), "experiment 1"),
  test(B, sub("_.$", "", colnames(B$m)),
       c("WT_16h_vs_0h" = "WT_16h-WT_0h", "RaptorKO_vs_WT_0h" = "KO_0h-WT_0h", "RaptorKO_vs_WT_16h" = "KO_16h-WT_16h"), "experiment 2"))
dir.create(file.path(study, "results"), showWarnings = FALSE, recursive = TRUE)
write.csv(r, file.path(study, "results/all_comparisons.csv"), row.names = FALSE, quote = TRUE)

# Mouse to human: the human gene that most databases agree on, at least 3 of them, no ties.
genes <- sort(unique(r$gene))
o <- orthologs(genes = genes, species = "mouse", human = FALSE, min_support = 1, top = FALSE)
map <- do.call(rbind, lapply(genes, function(g) {
  q <- o[o$symbol == g, ]
  if (!nrow(q)) return(data.frame(mouse = g, human = "", databases = 0, note = "no human match"))
  top <- max(q$support_n); h <- sort(unique(q$human_symbol[q$support_n == top]))
  if (top < 3) return(data.frame(mouse = g, human = "", databases = top, note = "fewer than 3 databases agree"))
  if (length(h) > 1) return(data.frame(mouse = g, human = "", databases = top, note = paste("tie:", paste(head(h, 6), collapse = "/"))))
  data.frame(mouse = g, human = h, databases = top, note = "")
}))
dir.create("reference", showWarnings = FALSE)
write.csv(map, "reference/mouse_to_human.csv", row.names = FALSE, quote = TRUE)
cat(nrow(map), "mouse genes;", sum(map$human != ""), "matched to human\n")
writeLines(c(paste("R", getRversion()), paste("limma", packageVersion("limma")),
             paste("babelgene", packageVersion("babelgene")), paste("HGNChelper", packageVersion("HGNChelper"))),
           file.path(study, "results/software.txt"))
