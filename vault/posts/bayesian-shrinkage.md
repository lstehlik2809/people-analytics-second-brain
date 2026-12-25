---
title: Using Bayesian shrinkage in reporting employee turnover
description: When you report turnover rates by team, do you take into account the size of individual teams, or do you take the turnover rate numbers as they are?
date: '2023-07-03'
tags:
- employee-turnover
- hr-metrics
- bayesian-statistics
- multilevel-modeling
- r
original: https://blog-about-people-analytics.netlify.app/posts/2023-07-03-bayesian-shrinkage/
---

It's a no-brainer that when comparing team performance on retention, the departure of one person in small teams with fewer members will have a more significant impact on turnover rates than it does in larger teams. However, this creates room for potential misinterpretation and inadequate actions.

It's related to the well-known phenomenon of variation being more likely in smaller samples. Fans of Daniel Kahneman and Amos Tversky will probably recall the famous [cognitive bias of insensitivity to sample size](https://en.wikipedia.org/wiki/Insensitivity_to_sample_size) which occurs when people judge the probability of obtaining a statistic regardless of sample size.

One way to reduce this effect is [Bayesian shrinkage](https://en.wikipedia.org/wiki/Shrinkage_(statistics)). This approach, which serves as a kind of [regularization](https://en.wikipedia.org/wiki/Regularization_(mathematics)), involves borrowing information from the overall company turnover rate to influence the turnover rate of smaller teams. It works by "shrinking" the turnover rate of smaller teams towards the company average, and thus creating a balance between the observed rate and the company average.

It's not dissimilar to what one intuitively does when deciding what movie to watch or what restaurant to go to, when movies and restaurants vary widely in the number of ratings available.

You can see this approach in action on the chart below. The smaller the team and the further its turnover rate is from the company-wide turnover rate (the vertical dashed line), the more the turnover rate estimate for that team is shifted towards the company-wide value (the distance between the red cross and the black dot) - see, for example, teams 4 and 6. For comparison, check teams 12 and 9 that don't show much of a shrinkage effect due to the big size and small distance from the company-wide turnover rate, respectively.      

```r
# uploading the necessary libraries
library(tidyverse) # data manipulation and dataviz
library(brms) # bayesian stats
library(cmdstanr) # bayesian stats
library(ggdist) # dataviz

# creating artificial data
# setting a seed for reproducibility
set.seed(123)
# number of teams
nTeams <- 12
# generating team sizes ranging from 10 to 100
teamSizes <- sample(10:100, nTeams, replace = TRUE)
# generating 'true' turnover rates from a beta distribution
trueRates <- rbeta(nTeams, 2, 10)
# for each team, simulating the number of employees who left
numberLeft <- rbinom(nTeams, teamSizes, trueRates)
# generating team IDs
teamId <- as.character(1:nTeams)
# creating the data frame
teamsData <- data.frame(teamId, teamSizes, numberLeft)

# fitting multilevel Bayesian logistic regression with wide, uninformative priors
model <- brms::brm(
  numberLeft | trials(teamSizes) ~ 1 + (1 | teamId),
  data = teamsData,
  family = binomial(link = "logit"),
  prior = prior(normal(0, 10), class = "Intercept"),
  chains = 4,
  iter = 5000,
  control = list(adapt_delta = 0.95),
  seed = 123,
  backend = "cmdstanr",
  refresh = 0,
  silent = 2
)

# model summary
#summary(model)
#fixef(model)
#ranef(model)

# extracting the posterior samples
#parnames(model)
posteriorDraws <- as_draws_df(model, variable = "Intercept", regex = TRUE) %>%
  # Exclude the auxiliary Intercept parameter in recent versions of brms.
  tibble::as_tibble() %>%
  dplyr::select(b_Intercept, starts_with("r_teamId[")) %>%
  tidyr::pivot_longer(cols = -b_Intercept, names_to = "teamId", values_to = "paramValues") %>%
  dplyr::mutate(
    teamId = stringr::str_extract(teamId, "\\d+"),
    team = stringr::str_glue("Team {teamId}"),
    logOdds = paramValues + b_Intercept,
    estimatedTR = exp(logOdds) / (1 + exp(logOdds))
    ) %>%
  dplyr::left_join(teamsData %>% dplyr::select(teamId, teamSizes), by = "teamId") %>%
  dplyr::mutate(
    team = stringr::str_glue("{team} (n={teamSizes})"),
    team = forcats::fct_reorder(factor(team), as.numeric(teamId))
    )

# computing fixed, population-level effect estimate
fixedEffect <- 1 / (1 + exp(-1*fixef(model)[1]))

# computing observed turnover rate by team
observedRT <- teamsData %>%
  dplyr::mutate(team = stringr::str_glue("Team {teamId}")) %>%
  dplyr::mutate(
    observedRT = numberLeft/teamSizes,
    team = stringr::str_glue("{team} (n={teamSizes})"),
    team = forcats::fct_reorder(factor(team), as.numeric(teamId))
  )

```

```r
# Use only the 12 team effects from the fitted model above.
nTeams <- nrow(observedRT)
stopifnot(n_distinct(posteriorDraws$teamId) == nTeams, !anyNA(posteriorDraws$teamId))
rates <- posteriorDraws %>%
  mutate(y = nTeams + 1 - as.numeric(teamId), focus = teamId %in% c("4", "6", "12", "9"))
teams <- rates %>%
  group_by(teamId, y, focus) %>%
  summarise(estimate = median(estimatedTR), .groups = "drop") %>%
  left_join(observedRT, by = "teamId")
pct <- scales::label_percent(accuracy = 0.1)
pooled <- sum(teams$numberLeft) / sum(teams$teamSizes)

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

ggplot(rates, aes(estimatedTR, y, group = teamId)) +
  geom_rect(data = filter(teams, focus), inherit.aes = FALSE,
            aes(ymin = y - 0.27, ymax = y + 0.69),
            xmin = -0.02, xmax = 0.89, fill = "#EBF3F6") +
  ggdist::stat_halfeye(aes(fill = focus), .width = c(0.8, 0.95),
                       point_interval = "median_hdi", normalize = "groups",
                       orientation = "horizontal", scale = 0.68, colour = "black") +
  scale_fill_manual(values = c("TRUE" = "#65AABB", "FALSE" = "#C8E1EB")) +
  annotate("segment", x = fixedEffect, xend = fixedEffect, y = 0.6, yend = 12.73,
           colour = ink, linewidth = 0.5, linetype = "dashed") +
  geom_point(data = teams, aes(x = observedRT), shape = 3, size = 3.3,
             stroke = 1.2, colour = rust) +
  geom_text(data = teams, aes(x = 0.66, label = pct(observedRT)), size = 4.3,
            colour = rust) +
  geom_text(data = teams, aes(x = 0.82, label = pct(estimate)), size = 4.3,
            colour = ink, fontface = "bold") +
  annotate("text", x = c(0.66, 0.82), y = 13.16, label = c("Observed", "Median"),
           colour = c(rust, ink), fontface = "bold", size = 4.1) +
  scale_y_continuous(breaks = teams$y,
                     labels = sprintf("Team %s   %d/%d", teams$teamId,
                                      teams$numberLeft, teams$teamSizes)) +
  scale_x_continuous(breaks = (0:5)/10, labels = scales::label_percent(),
                     expand = expansion(add = 0.015)) +
  labs(title = "How much do team turnover estimates shift?",
       subtitle = sprintf("Crosses show observed turnover. Black dots show posterior medians.\nThe dashed line marks the model baseline (%s). Shading highlights\nteams 4, 6, 9 and 12. Fractions show departures / team size.", pct(fixedEffect)),
       x = "Team turnover rate", y = NULL,
       caption = sprintf("Thick and thin lines show 80%% and 95%% highest density intervals.\nEach density is scaled to its own peak. The baseline is the inverse logit\nof the mean population intercept. Observed turnover overall was %s.\nSimulated data.", pct(pooled))) +
  style + theme(panel.grid = element_blank())

```

![Simulated turnover rates. Teams 4 and 6 show larger shifts toward the model baseline than teams 9 and 12. Black dots are posterior medians with 80% and 95% highest density intervals.](./bayesian-shrinkage/unnamed-chunk-2-1.png)

If you are trying to deal with this effect in your reporting practice, can you share the approach you use and serves you well?

<!-- RELATED:BEGIN -->
## Related notes
- [[turnover-signal-and-noise|Nothing changed. The dashboard disagrees.]]
- [[retention-break-even|How many fewer people would have to quit for a retention pilot to pay for itself?]]
- [[euptd-pay-gap-reporting|Pay gap estimation for small worker categories]]
- [[contagious-turnover|Is contagious turnover overrated? Probably only if you ignore the managers.]]
- [[multilevel-modeling|Multilevel modeling in people analytics]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-07-03-bayesian-shrinkage/) on my blog.
