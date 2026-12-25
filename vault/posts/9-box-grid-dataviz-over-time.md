---
title: Tracking talent moves in the (in)famous 9-box grid over time
description: Crowdsourcing ideas for effective ways to visualize talent moves in the 9-box grid over time.
date: '2025-08-20'
tags:
- data-visualization
- performance-management
- r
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

# Filter for employees who started in the source cell and have data for both years ("Movers")
movers_data <- talent_data_wide %>%
  filter(id %in% source_employee_ids, !is.na(year2_perf))

# Calculate transition percentages for labels based only on "Movers"
total_movers <- nrow(movers_data)

label_data <- movers_data %>%
  group_by(year2_perf, year2_pot) %>%
  summarise(count = n(), .groups = 'drop') %>%
  mutate(
    percentage = count / total_movers * 100,
    label_text = sprintf("%d (%.1f%%)", count, percentage),
    x_pos = year2_perf - 0.06,
    y_pos = year2_pot - 0.1
  )

# Prepare data for plotting trajectories (only for "Movers")
jitter_amount <- 0.3
movers_long <- movers_data %>%
  pivot_longer(cols = -id, names_to = c("year", ".value"), names_pattern = "year(.)_(.*)") %>%
  mutate(
    perf_jitter = perf - 0.5 + runif(n(), -jitter_amount, jitter_amount),
    pot_jitter = pot - 0.5 + runif(n(), -jitter_amount, jitter_amount),
    year = factor(year, levels = c("1", "2"), labels = c("2024", "2025"))
  )

# Prepare data for plotting new hires in 2025
new_hires_long <- new_hires_data %>%
  pivot_longer(cols = -id, names_to = c("year", ".value"), names_pattern = "year(.)_(.*)") %>%
  filter(!is.na(perf)) %>%
  mutate(
    perf_jitter = perf - 0.5 + runif(n(), -jitter_amount, jitter_amount),
    pot_jitter = pot - 0.5 + runif(n(), -jitter_amount, jitter_amount),
    year = "2025"
  )

# --- 4. CHART GENERATION ---
axis_labels <- c("Low", "Medium", "High")
axis_breaks <- c(0.5, 1.5, 2.5)
ink <- "#182F3B"
petrol <- "#155D73"
brick <- "#AD491C"

# Each line represents one person rated in both years.
# The random positions within boxes only separate overlapping points.
stayed <- sum(movers_data$year2_perf == start_perf_filter &
              movers_data$year2_pot == start_pot_filter)
points_by_year <- bind_rows(
  mutate(movers_long, key = if_else(year == "2024", "2024 start", "2025 rating")),
  mutate(new_hires_long, key = "2025 new hire")
) %>%
  mutate(key = factor(key, levels = c("2024 start", "2025 rating", "2025 new hire")))

ggplot() +
  annotate("rect", xmin = start_perf_filter - 1, xmax = start_perf_filter,
           ymin = start_pot_filter - 1, ymax = start_pot_filter, fill = "#EBF3F6") +
  geom_vline(xintercept = 0:3, colour = "#B8C9D1", linewidth = 0.4) +
  geom_hline(yintercept = 0:3, colour = "#B8C9D1", linewidth = 0.4) +
  annotate("rect", xmin = start_perf_filter - 1, xmax = start_perf_filter,
           ymin = start_pot_filter - 1, ymax = start_pot_filter,
           fill = NA, colour = petrol, linewidth = 0.8) +
  geom_path(data = movers_long, aes(perf_jitter, pot_jitter, group = id),
            colour = "#587187", alpha = 0.50, linewidth = 0.35) +
  geom_point(data = points_by_year, aes(perf_jitter, pot_jitter,
                                        fill = key, shape = key, size = key),
             colour = "white", stroke = 0.35, alpha = 0.85) +
  geom_label(data = label_data, aes(x = x_pos, y = y_pos, label = label_text),
            fill = "white", linewidth = 0, label.padding = grid::unit(0.13, "lines"),
            fontface = "bold", colour = ink, size = 4.5, hjust = 1) +
  annotate("text", x = start_perf_filter - 0.5, y = start_pot_filter - 0.90,
           label = "2024 start", colour = petrol, size = 4.2, fontface = "bold") +
  scale_fill_manual(values = c(petrol, brick, brick), name = NULL) +
  scale_shape_manual(values = c(21, 21, 24), name = NULL) +
  scale_size_manual(values = c(2.7, 2.7, 4.1), name = NULL) +
  scale_x_continuous("Performance", limits = c(0, 3), breaks = axis_breaks,
                     labels = axis_labels, expand = expansion(add = 0.01)) +
  scale_y_continuous("Potential", limits = c(0, 3), breaks = axis_breaks,
                     labels = axis_labels, expand = expansion(add = 0.01)) +
  coord_fixed() +
  labs(
    title = sprintf("%d of %d employees stayed in the same box", stayed, total_movers),
    subtitle = sprintf("In 2024, all %d had %s performance and %s potential.\nEach line connects one person’s ratings in 2024 and 2025.",
                       total_movers, tolower(axis_labels[start_perf_filter]),
                       tolower(axis_labels[start_pot_filter])),
    caption = sprintf(paste("Dots are spread randomly within each box to reduce overlap.",
                            "Counts and percentages cover only the %d people rated in both years.",
                            "They exclude the %d who left and %d new hires. Simulated data.", sep = "\n"),
                      total_movers, n_leavers, n_new_hires)
  ) +
  theme_minimal(base_size = 13) +
  theme(
    plot.title.position = "plot",
    plot.title = element_text(size = 17, face = "bold", colour = ink),
    plot.subtitle = element_text(colour = "#395160", margin = margin(t = 5)),
    plot.caption.position = "plot",
    plot.caption = element_text(size = 11, colour = "#435969", hjust = 0,
                                margin = margin(t = 9), lineheight = 1.1),
    legend.position = "top", legend.justification = "left",
    legend.text = element_text(size = 12, colour = ink),
    legend.margin = margin(6, 0, 6, 0),
    axis.text = element_text(size = 12, colour = "#354C5B"),
    axis.title = element_text(colour = ink),
    panel.grid = element_blank(),
    plot.background = element_rect(fill = "white", colour = NA),
    plot.margin = margin(8, 10, 8, 8)
  )

```

![All 92 people rated in both years started in the bottom-left box in 2024, with low performance and low potential. Lines connect each person’s two ratings. In 2025, 61 stayed, 15 moved up, 13 moved right and 3 moved diagonally. Ten new hires are triangles. Positions within boxes are random.](./9-box-grid-dataviz-over-time/unnamed-chunk-1-1.png)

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
