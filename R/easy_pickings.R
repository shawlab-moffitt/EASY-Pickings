# EASY-Pickings in R
#
#   source("R/easy_pickings.R")
#   sets <- ep_sets("human")              # named list: fgsea, GSVA, ssGSEA
#   t2g  <- ep_term2gene("human")         # two columns: clusterProfiler
#   ep_explain(my_results)                # adds what each set means to a results table
#
# Needs only base R. `path` is the repository folder, or its web address once the repository is public.

ep_path <- function() getOption("easy_pickings", ".")

ep_file <- function(path, ...) {
  f <- paste(sub("/$", "", path), ..., sep = "/")
  if (!grepl("^https?://", f) && !file.exists(f))
    stop("Can't find ", f, ". Set options(easy_pickings = \"path/to/EASY-Pickings\").", call. = FALSE)
  f
}

ep_term2gene <- function(species = c("human", "mouse"), path = ep_path()) {
  species <- match.arg(species)
  read.delim(ep_file(path, "exports", sprintf("EASY-Pickings.%s.tsv", species)), quote = "", colClasses = "character")
}

ep_sets <- function(species = c("human", "mouse"), path = ep_path()) {
  x <- ep_term2gene(match.arg(species), path)
  lapply(split(x$gene, factor(x$term, levels = unique(x$term))), as.character)
}

ep_cards <- function(path = ep_path())
  read.delim(ep_file(path, "exports", "EASY-Pickings.cards.tsv"), quote = "", colClasses = "character")

# Genes that were measured in the study behind a set. For testing your own data, use the genes measured there instead.
ep_background <- function(name, path = ep_path()) {
  cards <- ep_cards(path)
  if (!name %in% cards$name) stop("No set called ", name, call. = FALSE)
  readLines(ep_file(path, cards$background[cards$name == name]))
}

# Add the meaning of each set to a results table from fgsea, clusterProfiler, GSVA with limma, or your own code.
# Rows that are not EASY-Pickings sets get NA.
ep_explain <- function(results, column = NULL, path = ep_path()) {
  if (inherits(results, c("gseaResult", "enrichResult"))) results <- results@result
  results <- as.data.frame(results)
  cards <- ep_cards(path)
  if (is.null(column)) {
    hit <- vapply(results, function(v) sum(as.character(v) %in% cards$name), numeric(1))
    column <- if (length(hit) && max(hit) > 0) names(hit)[which.max(hit)] else NULL
  }
  key <- if (is.null(column)) rownames(results) else as.character(results[[column]])
  if (is.null(column)) results <- cbind(set = key, results)
  i <- match(key, cards$name)
  if (all(is.na(i))) warning("No EASY-Pickings sets found in these results.")
  cbind(results, cards[i, c("measured_in", "status", "kind", "means", "other_causes", "cannot_tell", "confirm", "pmid")], row.names = NULL)
}
