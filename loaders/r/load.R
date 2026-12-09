# Load a table of this repository with its key checked. Blank cells stay blank text, or become NA when
# numeric = TRUE, never zero. Requires jsonlite.
# Usage: source("loaders/r/load.R"); params <- load_table("sped_formula_parameters_panel", numeric = TRUE)
load_table <- function(table, root = ".", numeric = FALSE) {
  pkg <- jsonlite::fromJSON(file.path(root, "datapackage.json"), simplifyVector = FALSE)
  res <- Filter(function(r) identical(r$name, table), pkg$resources)
  if (length(res) != 1) stop("no table named ", table, " in datapackage.json")
  res <- res[[1]]
  df <- read.csv(file.path(root, res$path), colClasses = "character", na.strings = character(0),
                 check.names = FALSE, encoding = "UTF-8")
  key <- unlist(res$schema$primaryKey)
  if (length(key) > 0) {
    k <- df[key]
    if (any(k == "", na.rm = TRUE) || anyDuplicated(k) > 0) stop(table, ": key ", paste(key, collapse = ", "),
                                                                   " has a blank or a duplicate")
  }
  if (numeric) {
    for (f in res$schema$fields) {
      if (f$type %in% c("integer", "number")) {
        v <- df[[f$name]]
        v[v == ""] <- NA
        df[[f$name]] <- as.numeric(v)
      }
    }
  }
  df
}
