---
title: Tracking talent moves in the (in)famous 9-box grid over time
description: Crowdsourcing ideas for effective ways to visualize talent moves in the 9-box grid over time.
date: '2025-08-20'
tags:
- data-visualization
- hr-management
original: https://blog-about-people-analytics.netlify.app/posts/2025-08-20-9-box-grid-dataviz-over-time/
---

In one of my projects, I’m really struggling to find an effective and intuitive way to visualize YoY movements of people within the [9-box grid](https://www.aihr.com/blog/9-box-grid/) - a well-known talent management tool combining information about people’s performance and potential.

Putting aside all the conceptual and philosophical objections to the 9-box - has anyone come across a good way to visualize this? Or had a good experience with something that worked?

I tried a Sankey chart, which usually does a great job at showing transitions, but in this case it didn’t preserve the “2D logic” behind the grid - or at least I couldn’t figure out how to make it work.

The best idea I’ve got so far is shown below, including the R code behind it. It sort of does the job, but only if I visualize it cell by cell, which isn’t ideal, especially outside the dashboard environment 🫤

```r
# --- 1. SETUP ---
# Load libraries
library(tidyverse)

# --- SET PARAMETERS FOR STARTING CELL ---
# Change these values (from 1 to 3) to filter for a different starting cell.
# 1 = Low, 2 = Medium, 3 = High
start_perf_filter <- 1
start_pot_filter <- 1


# --- 2. SAMPLE DATA GENERATION ---
# Set a seed for reproducibility of the random data
set.seed(42)

n_employees <- 1000

# Helper function to generate scores
generate_scores <- function(n) {
  score1 <- sample(1:3, n, replace = TRUE)
  score2 <- sapply(score1, function(s) {
    change <- runif(1)
    if (change < 0.6) s # 60% chance to stay
    else if (change < 0.8) min(3, s + 1) # 20% chance to increase
    else max(1, s - 1) # 20% chance to decrease
  })
  list(score1 = score1, score2 = score2)
}

# Create the initial wide-format data frame
perf <- generate_scores(n_employees)
pot <- generate_scores(n_employees)

talent_data_wide <- data.frame(
  id = 1:n_employees, # Using numeric IDs instead of names
  year1_perf = perf$score1,
  year1_pot = pot$score1,
  year2_perf = perf$score2,
  year2_pot = pot$score2
)

# --- 3. DATA PROCESSING, SIMULATING LEAVERS & NEW HIRES ---

# Identify employees who started in the specified cell
source_employee_ids <- talent_data_wide %>%
  filter(year1_perf == start_perf_filter & year1_pot == start_pot_filter) %>%
  pull(id)

# Simulate leavers: randomly select 15% of source employees to have NA in year 2
leaver_ids <- sample(source_employee_ids, size = floor(0.15 * length(source_employee_ids)))
talent_data_wide <- talent_data_wide %>%
  mutate(
    year2_perf = ifelse(id %in% leaver_ids, NA, year2_perf),
    year2_pot = ifelse(id %in% leaver_ids, NA, year2_pot)
  )
n_leavers <- length(leaver_ids)

# Simulate new hires: add 10 new people assigned to the source cell in year 2
n_new_hires <- 10
new_hires_data <- tibble(
  id = (n_employees + 1):(n_employees + n_new_hires),
  year1_perf = NA,
  year1_pot = NA,
  year2_perf = start_perf_filter,
  year2_pot = start_pot_filter
)

# Combine original data with new hires
talent_data_wide <- bind_rows(talent_data_wide, new_hires_data)

# Compare destinations only for people who started in the selected cell
# and have both ratings. New hires and leavers are reported separately.
rated <- talent_data_wide %>%
  filter(id %in% source_employee_ids, !is.na(year2_perf), !is.na(year2_pot))
n_rated <- nrow(rated)
stopifnot(n_rated > 0, n_rated + n_leavers == length(source_employee_ids))

cells <- rated %>%
  count(year2_perf, year2_pot) %>%
  complete(year2_perf = 1:3, year2_pot = 1:3, fill = list(n = 0L)) %>%
  mutate(same = year2_perf == start_perf_filter & year2_pot == start_pot_filter,
         shade = case_when(same ~ "Same", n > 0 ~ "Moved", TRUE ~ "Empty"),
         share = n / n_rated,
         detail = case_when(
           same ~ sprintf("%.1f%% stayed", 100 * share),
           n > 0 ~ sprintf("%.1f%% moved", 100 * share),
           TRUE ~ ""
         ))
stayed <- sum(cells$n[cells$same])
levels_3 <- c("Low", "Medium", "High")
stopifnot(sum(cells$n) == n_rated, sum(cells$same) == 1)

ink <- "#182F3B"
petrol <- "#155D73"
slate <- "#587187"
style <- theme_minimal(base_size = 13) +
  theme(
    plot.title.position = "plot",
    plot.title = element_text(size = 17, face = "bold", colour = ink),
    plot.subtitle = element_text(colour = "#395160", margin = margin(b = 12)),
    plot.caption.position = "plot",
    plot.caption = element_text(size = 11, colour = "#435969",
                                hjust = 0, margin = margin(t = 10)),
    axis.text = element_text(size = 12, colour = "#354C5B"),
    axis.title = element_text(colour = ink),
    axis.title.x = element_text(margin = margin(t = 7)),
    panel.grid.minor = element_blank(),
    panel.grid.major = element_line(colour = "#DFE6EA"),
    strip.text = element_text(size = 13, face = "bold", colour = ink, hjust = 0),
    plot.margin = margin(8, 12, 8, 8)
  )

ggplot(cells, aes(year2_perf, year2_pot)) +
  geom_tile(aes(fill = shade), width = 0.96, height = 0.94) +
  geom_text(aes(label = n, colour = shade), nudge_y = 0.10, size = 7,
            fontface = "bold") +
  geom_text(aes(label = detail, colour = shade), nudge_y = -0.19, size = 4.2) +
  scale_fill_manual(values = c(Same = petrol, Moved = "#D2E5EF", Empty = "#F2F5F6")) +
  scale_colour_manual(values = c(Same = "white", Moved = ink, Empty = "#667C89")) +
  scale_x_continuous(breaks = 1:3, labels = levels_3, expand = c(0, 0)) +
  scale_y_continuous(breaks = 1:3, labels = levels_3, expand = c(0, 0)) +
  labs(
    title = sprintf("%d stayed in the same box and %d moved", stayed, n_rated - stayed),
    subtitle = sprintf("In 2024, %d people started with %s performance and %s potential.\nThe grid shows 2025 ratings for the %d who remained.",
                       length(source_employee_ids), tolower(levels_3[start_perf_filter]),
                       tolower(levels_3[start_pot_filter]), n_rated),
    x = "Performance in 2025", y = "Potential in 2025",
    caption = sprintf("Simulated data. Shares exclude %d leavers and %d new hires.\nNew hires entered the selected starting box in 2025.",
                      n_leavers, n_new_hires)
  ) +
  style +
  theme(legend.position = "none", panel.grid.major = element_blank(),
        axis.title.y = element_text(margin = margin(r = 8)),
        plot.subtitle = element_text(size = 12.5, lineheight = 1.15),
        plot.caption = element_text(lineheight = 1.1))

```

![Of 92 people rated again, 61 stayed in the low performance and low potential box and 31 moved. The percentages exclude leavers and new hires.](./9-box-grid-dataviz-over-time/unnamed-chunk-1-1.png)

Would be super grateful for any tips or suggestions on dataviz tools or approaches worth exploring 🙏

<!-- RELATED:BEGIN -->
## Related notes
- [[xmr-charts-in-people-analytics|Do you use XmR charts for People Analytics use cases?]]
- [[org-chart-and-collaboration|Org chart and collaboration]]
- [[turnover-signal-and-noise|Nothing changed. The dashboard disagrees.]]
- [[most-hr-dashboards-shouldnt-be-built|Most HR dashboards shouldn't be built.]]
- [[tenure-vs-satisfaction|Simulating the "survivorship" effect in employee satisfaction data over time]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2025-08-20-9-box-grid-dataviz-over-time/) on my blog.
