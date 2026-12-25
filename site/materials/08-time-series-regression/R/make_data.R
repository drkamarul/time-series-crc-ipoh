# Simulate daily respiratory visits to an emergency department, with PM2.5 and temperature.
# SIMULATED DATA, for teaching only. No real patients or measurements.
# Run from the folder 08-time-series-regression:  source("R/make_data.R")

library(tidyverse)
set.seed(2027)

dates <- seq(as.Date("2023-01-01"), as.Date("2024-12-31"), by = "day")
n <- length(dates)
doy <- yday(dates)

# Temperature: a small yearly wave plus day-to-day variation that carries over
temp <- 28.2 + 1.1 * cos(2 * pi * (doy - 135) / 365.25) +
  as.numeric(arima.sim(list(ar = 0.7), n, sd = 0.6))

# PM2.5: higher on hot days, plus two haze episodes
haze <- 65 * exp(-((as.numeric(dates - as.Date("2023-10-03"))) / 11)^2) +
  45 * exp(-((as.numeric(dates - as.Date("2024-08-10"))) / 9)^2)
pm25 <- pmax(6, 22 + 5 * (temp - 28.2) + haze +
               as.numeric(arima.sim(list(ar = 0.3), n, sd = 6)))

# Visits: slow rise, busy Mondays, heat, and PM2.5 from the day before.
# The PM2.5 effect is a curve that flattens when the air is very bad.
wk <- c(1.16, 1.05, 1.00, 0.98, 1.00, 0.90, 0.88)[wday(dates, week_start = 1)]
pm_yesterday <- lag(pm25, default = pm25[1])
carry_over <- as.numeric(arima.sim(list(ar = 0.65), n, sd = 0.055))
expected <- (52 + 0.010 * seq_len(n)) * wk *
  exp(0.34 * (1 - exp(-(pm_yesterday - 6) / 35)) + 0.045 * (temp - 28.2) + carry_over)

respiratory <- tibble(
  date = dates,
  visits = rpois(n, expected),
  pm25 = round(pm25, 1),
  temperature = round(temp, 1)
)
write_csv(respiratory, "data/respiratory_daily.csv")
