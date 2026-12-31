# Add EASY-Pickings to the built-in gene sets of EASY or PATH-SURVEYOR.
#
#   Rscript R/add_to_app.R human  <app's gene set .RData>  <app's category table .txt>
#
# It writes two new files beside the originals, ending in _EP, and prints the two lines to change in app.R.
# Your original files are never changed. Needs only base R. Run it from the EASY-Pickings folder.

a <- commandArgs(TRUE)
if (length(a) != 3 || !a[1] %in% c("human", "mouse")) stop("Use: Rscript R/add_to_app.R human|mouse <gene sets .RData> <category table .txt>", call. = FALSE)
load_one <- function(f) { e <- new.env(); n <- load(f, envir = e); if (length(n) != 1) stop(f, " should hold one list", call. = FALSE); get(n, envir = e) }

gs <- load_one(a[2])
cats <- read.delim(a[3], check.names = FALSE, colClasses = "character", quote = "\"", comment.char = "")
kind <- if (ncol(cats) == 3) "EASY" else if (ncol(cats) == 4) "PATH-SURVEYOR" else stop("The category table should have 3 columns (EASY) or 4 (PATH-SURVEYOR), and this one has ", ncol(cats), call. = FALSE)
new <- load_one(sprintf("exports/EASY-Pickings.%s.RData", a[1]))
add <- read.delim(sprintf("exports/EASY-Pickings.%s.categories_%s.txt", a[1], kind), check.names = FALSE, colClasses = "character", quote = "")
names(add) <- names(cats)

# Running it again replaces the earlier EASY-Pickings sets instead of adding them twice
old <- cats[[ncol(cats)]][cats[[1]] == "EASY-Pickings"]
gs <- gs[!names(gs) %in% old]; cats <- cats[cats[[1]] != "EASY-Pickings", ]
clash <- intersect(names(gs), names(new))
if (length(clash)) stop("The app already has sets with these names: ", paste(clash, collapse = ", "), call. = FALSE)

gs <- c(gs, new); cats <- rbind(cats, add)
out <- function(f) sub("(_EP)?(\\.[A-Za-z]+)$", "_EP\\2", f)
save(gs, file = out(a[2]))
write.table(cats, out(a[3]), sep = "\t", quote = FALSE, row.names = FALSE)
cat(kind, ": added", length(new), "sets, now", length(gs), "in total\n\nIn app.R, point the gene set file and the category table to:\n ", out(a[2]), "\n ", out(a[3]), "\n")
