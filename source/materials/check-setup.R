# Basic Time Series Analysis Workshop, CRC Ipoh
# This script installs the packages we need, then checks that they work.
# How to run it: open this file in Positron and click "Source R File"
# (the run button at the top right of the script).
# The first run can take 10 minutes or more. Please keep the internet on.

packages <- c("tidyverse", "fpp3", "gtsummary", "urca", "rmarkdown")

# 1. Install only what is missing
missing <- setdiff(packages, rownames(installed.packages()))
if (length(missing) > 0) {
  message("Installing: ", paste(missing, collapse = ", "))
  # Keep the download site already set (Posit Cloud has its own fast one);
  # otherwise use the main R site.
  repo <- getOption("repos")
  if (length(repo) == 0 || "@CRAN@" %in% repo) {
    repo <- "https://cloud.r-project.org"
  }
  install.packages(missing, repos = repo)
}

# 2. Check each item
check <- function(label, code) {
  ok <- tryCatch(isTRUE(suppressWarnings(suppressMessages(code))),
                 error = function(e) FALSE)
  cat(if (ok) "[ OK ]     " else "[ PROBLEM ]", label, "\n")
  ok
}

cat("\nChecking your computer\n----------------------\n")

results <- c(
  check("R is version 4.3 or newer", getRversion() >= "4.3"),
  check("tidyverse loads", require("tidyverse", quietly = TRUE)),
  check("fpp3 loads",      require("fpp3", quietly = TRUE)),
  check("gtsummary loads", require("gtsummary", quietly = TRUE)),
  check("rmarkdown is installed (needed for Quarto files)",
        requireNamespace("rmarkdown", quietly = TRUE)),
  check("A small table can be made", {
    inherits(tbl_summary(mtcars, include = mpg), "gtsummary")
  }),
  check("A small forecast can be made", {
    beer <- filter(aus_production, year(Quarter) >= 2000)
    fit <- model(beer, ets = ETS(Beer), arima = ARIMA(Beer))
    nrow(forecast(fit, h = 4)) == 8
  })
)

cat("----------------------\n")
if (all(results)) {
  cat("ALL GOOD. You are ready for the workshop.\n")
} else {
  cat("Something needs fixing. Take a photo of this screen and send it to the organiser.\n")
}
