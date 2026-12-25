---
title: In need of multilevel correlations?
description: A post about a great R package to reach for when you need to calculate correlations on nested data.
date: '2023-04-18'
tags:
- statistics
- multilevel-modeling
- r
original: https://blog-about-people-analytics.netlify.app/posts/2023-04-18-multilevel-correlation/
---

I am currently in the middle of a project where I am working with nested data and need to report multilevel correlations.

To my surprise, for quite a long time I couldn't find any libraries in the R or Python ecosystems that provided an easy-to-use implementation of this type of analysis. I thought I would have to code it from scratch using Stan or JAGS.

Fortunately, I discovered a fantastic correlation package (part of the easystats universe) that can compute various types of correlations, including multilevel correlations, partial correlations, Bayesian correlations, polychoric correlations, biweight correlations, distance correlations, and more.

Since nested data is (almost) everywhere, consider trying this package as it can make your life as an analyst a little bit easier 😉 Check out the code below to see it in action.

```r
# Uploading libraries and creating custom functions
library(tidyverse)
library(correlation)
library(MASS)

# Creating simulated dataset with nested data

# Setting some basic parameters of the dataset
num_teams <- 7
team_ids <- LETTERS[1:num_teams]
min_rows <- 35

# Defining function to generate data for a team with specified correlation
generate_team_data <- function(team_id, correlation, job_sat_mean, agility_maturity_mean) {

  # Creating covariance matrix
  covariance <- correlation * (20 * 50)
  means <- c(job_sat_mean, agility_maturity_mean)
  cov_matrix <- matrix(c(100, covariance, covariance, 2500), nrow = 2)

  # Generating correlated data
  data <- MASS::mvrnorm(n = min_rows, mu = means, Sigma = cov_matrix)

  # Scaling the data
  data[, 1] <- scale(data[, 1],center = FALSE,scale = TRUE)
  data[, 2] <- scale(data[, 2],center = FALSE,scale = TRUE)

  # Putting data into dataframe
  df <- data.frame(
    TeamID = team_id,
    JobSatisfaction = data[, 1],
    AgilityMaturity = data[, 2])

  return(df)

}

# Generating random means for job satisfaction and agility maturity for each of the teams within some range
set.seed(42)
job_sat_means <- runif(num_teams, min = -5, max = 5)
agility_maturity_means <- runif(num_teams, min = 40, max = 60)

# Generating random correlations for each of the teams team within some range
set.seed(421)
correlations <- runif(num_teams, min = -0.3, max = 0.4)

# Generating data for each team and store in a list
set.seed(123)
team_data <- mapply(generate_team_data, team_id = team_ids, correlation = correlations, job_sat_mean = job_sat_means, agility_maturity_mean = agility_maturity_means, SIMPLIFY = FALSE)

# Combining team data into a single data frame
simulated_data <- do.call(rbind, team_data)

# Computing multilevel Bayesian Pearson  correlation analysis
result <- correlation::correlation(
  simulated_data,
  method = "pearson",
  multilevel = TRUE,
  bayesian = TRUE
)

# Keep the multilevel result distinct from descriptive fits within teams.
team_stats <- simulated_data %>%
  group_by(TeamID) %>%
  summarise(r = cor(AgilityMaturity, JobSatisfaction), .groups = "drop") %>%
  mutate(label = sprintf("Team %s    r = %+.2f", TeamID, r))
points <- left_join(simulated_data, team_stats, by = "TeamID")

ink <- "#182F3B"
petrol <- "#155D73"
slate <- "#587187"
rust <- "#AD491C"

style <- theme_minimal(base_size = 13) +
  theme(
    text = element_text(colour = ink),
    plot.title.position = "plot", plot.caption.position = "plot",
    plot.title = element_text(size = 17, face = "bold", margin = margin(b = 6)),
    plot.subtitle = element_text(colour = "#395160", lineheight = 1.12,
                                 margin = margin(b = 13)),
    plot.caption = element_text(size = 11.5, colour = "#435969", hjust = 0,
                                lineheight = 1.12, margin = margin(t = 10)),
    axis.text = element_text(size = 12, colour = "#354C5B"),
    axis.title.x = element_text(margin = margin(t = 7)),
    panel.grid.minor = element_blank(), panel.grid.major.y = element_blank(),
    panel.grid.major.x = element_line(colour = "#DFE6EA", linewidth = 0.4),
    strip.text = element_text(size = 13, face = "bold", colour = ink, hjust = 0),
    legend.position = "none", plot.margin = margin(8, 12, 8, 8),
    plot.background = element_rect(fill = "white", colour = NA)
  )

ggplot(points, aes(AgilityMaturity, JobSatisfaction)) +
  geom_point(colour = petrol, size = 2.2, alpha = 0.72) +
  geom_smooth(method = "lm", formula = y ~ x, se = FALSE,
              colour = rust, linewidth = 0.9) +
  facet_wrap(~label, ncol = 2, axes = "all") +
  scale_x_continuous(breaks = -1:2, limits = c(-1, 2.85)) +
  scale_y_continuous(breaks = -2:3) +
  labs(title = "Agility and job satisfaction within teams",
       subtitle = sprintf("Multilevel Bayesian Pearson r = %.2f (95%% credible interval %.2f to %.2f).\nEach panel shows a separate within-team correlation and linear fit.",
                          result$r[1], result$CI_low[1], result$CI_high[1]),
       x = "Perceived organizational agility maturity (scaled)",
       y = "Job satisfaction (scaled)",
       caption = "Simulated data from seven teams, with 35 observations per team.\nAll panels use the same scales.") +
  style + theme(panel.grid.major.y = element_line(colour = "#DFE6EA", linewidth = 0.4),
                panel.spacing = grid::unit(1.1, "lines"))

```

![Seven groups of 35 simulated observations. Within-team slopes vary from negative to positive. The multilevel Pearson estimate is 0.37 with a 95% interval of 0.26 to 0.47.](./multilevel-correlation/unnamed-chunk-1-1.png)

<!-- RELATED:BEGIN -->
## Related notes
- [[multilevel-modeling|Multilevel modeling in people analytics]]
- [[mixed-level-ml|Beyond the “flat Earth”]]
- [[beyond-the-correlation|What might we miss when assessment scores and job ratings are strongly correlated?]]
- [[rwa|RWA – A go-to tool for key drivers analysis of employee survey data?]]
- [[latent-class-analysis|Latent Class Analysis of responses from employee surveys]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-04-18-multilevel-correlation/) on my blog.
