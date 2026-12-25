---
title: Multilevel modeling in people analytics
description: Don't chase (statistical) ghosts and use multilevel models instead!
date: '2022-09-17'
tags:
- multilevel-modeling
- bayesian-statistics
- collaboration
- engagement-and-satisfaction
- r
original: https://blog-about-people-analytics.netlify.app/posts/2022-09-17-multilevel-modeling/
---

In one of [our](https://www.timeisltd.com/) projects, where we were trying to find out how collaborative behavior relates to employee engagement, we repeatedly came across patterns that reminded the client of internally well-known differences between the behavior of teams from different parts of the company. For example, we found that more frequent participation in short and small meetings was related to lower employee engagement. This pattern matched well the client's observation that one particular part of the company had regular daily stand-up meetings and also lower engagement scores compared to the rest of the company due to some other aspects of their work. As further analysis confirmed, this pattern was really just a statistical artifact caused by the coincidence of these two facts.  

One way analysts can protect themselves from this type of misleading conclusions is by using **multilevel or hierarchical models** that take into account the fact that the **data have a nested structure**, i.e. that some observations are not independent of each other because they belong to the same higher-order group, e.g. to an organizational unit (one of the basic assumptions of most statistical models in use).

This is well illustrated in the graphs below. They show that the relationship between the number of monthly 1:1s that employees have with their line manager and their subjectively perceived support from their line manager is slightly positive across most groups of teams (shown by colored dots and lines), but when all teams are analyzed together, the relationship is rather negative (shown by black dots and lines).

```r
library(tidyverse)
library(patchwork)

data <- read_csv("data.csv")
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

# Restrict each fitted line to the observed range in that unit.
support_plot <- function(df, colour) {
  ggplot(df, aes(oneonones, mngsupport)) +
    geom_point(colour = colour, alpha = .35, size = 1.6) +
    geom_smooth(method = "lm", formula = y ~ x, se = FALSE,
                linewidth = 1.15, colour = colour) +
    scale_x_continuous(limits = c(0, 5.3), breaks = 0:5) +
    scale_y_continuous(limits = c(.45, .86), breaks = seq(.5, .8, .1),
                       labels = scales::label_percent()) +
    labs(x = NULL, y = NULL) +
    style + theme(plot.title = element_text(size = 13, face = "bold"))
}

overall <- support_plot(data, "black") +
  ggtitle(sprintf("All units together  ·  n = %d", nrow(data)))

units <- split(data, data$Unit)
panels <- imap(units, function(part, name) {
  support_plot(part, petrol) +
    ggtitle(sprintf("%s  ·  n = %d", name, nrow(part)))
})

# Identical scales for all five plots, including the smallest unit.
combined <- overall / wrap_plots(panels, ncol = 2) +
  plot_layout(heights = c(1, 2)) +
  plot_annotation(
    title = "The overall trend reverses in three of four units",
    subtitle = "Manager support  ·  Share of favorable responses",
    caption = "Average number of one-on-one meetings per month",
    theme = style + theme(plot.caption = element_text(size = 13, hjust = .5))
  )

combined

```

![Across 890 observations, more frequent one-on-ones were associated with slightly less perceived support overall. Slopes for units A, B and C were positive. Unit D had a negative slope and only 33 observations.](./multilevel-modeling/unnamed-chunk-1-1.png)


```r
# uploading libraries
library(brms)
library(cmdstanr)

# Use a dense mass matrix and a smaller step size to sample the
# correlated parameters in the original hierarchical model.
# Check convergence and divergences before interpreting the plot.
model <- brms::brm(
  brms::bf(mngsupport | trunc(lb = 0, ub = 1) ~ 1 + oneonones + (1 + oneonones | Unit)),
  data = data,
  family = gaussian(),
  chains = 4,
  iter = 3000,
  warmup = 1500,
  init = 0.1,
  control = list(metric = "dense_e", adapt_delta = 0.97, max_treedepth = 14),
  cores = 6,
  seed = 1234,
  backend = "cmdstanr",
  refresh = 0,
  silent = 2
)

# checking the fitted model
# summary(model)
# plot(model)
# brms::pp_check(model, ndraws = 100)


# fitting Bayesian non-hierarchical linear regression model
modelNonHierarchical <- brms::brm(
  brms::bf(mngsupport | trunc(lb = 0, ub = 1) ~ 1 + oneonones),
  data = data,
  family = gaussian(),
  chains = 3,
  iter = 3000,
  warmup = 1000,
  cores = 6,
  seed = 1234,
  backend = "cmdstanr",
  refresh = 0,
  silent = 2
)

# checking the fitted model
# summary(modelNonHierarchical)
# plot(modelNonHierarchical)
# brms::pp_check(modelNonHierarchical, ndraws = 100)

```

```r
# Predict the expected share of favorable responses at each frequency.
grid <- tibble(oneonones = seq(0, 6, by = .1))
pooled <- brms::posterior_epred(modelNonHierarchical, newdata = grid)

# Give each unit equal weight within each posterior draw.
unit_predictions <- lapply(unique(data$Unit), function(unit) {
  brms::posterior_epred(model, newdata = mutate(grid, Unit = unit),
                        re_formula = NULL)
})
hierarchical <- Reduce(`+`, unit_predictions) / length(unit_predictions)

# Summarize the draws only after averaging across units.
summarize_predictions <- function(draws, label) {
  q <- apply(draws, 2, quantile, probs = c(.025, .10, .25, .50, .75, .90, .975))
  tibble(model = label, oneonones = grid$oneonones,
         lower95 = q[1, ], upper95 = q[7, ], lower80 = q[2, ], upper80 = q[6, ],
         lower50 = q[3, ], upper50 = q[5, ], median = q[4, ])
}

predictions <- bind_rows(
  summarize_predictions(pooled, "Pooled model"),
  summarize_predictions(hierarchical, "Hierarchical model")
) %>% mutate(model = fct_inorder(model))

# Report sampler warnings alongside the intervals they affect.
diagnostics <- brms::nuts_params(model)
divergences <- subset(diagnostics, Parameter == "divergent__")$Value
note <- if (sum(divergences) > 0) {
  sprintf("Caution: %d of %s hierarchical draws diverged. Intervals may be biased.",
          sum(divergences), scales::comma(length(divergences)))
} else {
  "No divergent transitions in the hierarchical fit."
}

ggplot(predictions, aes(oneonones, median)) +
  geom_ribbon(aes(ymin = lower95, ymax = upper95), fill = "#DEECF2") +
  geom_ribbon(aes(ymin = lower80, ymax = upper80), fill = "#B2D3E1") +
  geom_ribbon(aes(ymin = lower50, ymax = upper50), fill = "#76AEC3") +
  geom_line(colour = ink, linewidth = 1.1) +
  facet_wrap(~model, nrow = 1) +
  scale_y_continuous(labels = scales::label_percent(accuracy = 1)) +
  scale_x_continuous(breaks = 0:6, expand = c(0, 0)) +
  labs(title = "The median trends point in opposite directions",
       subtitle = "Manager support  ·  Median predicted share of favorable responses",
       x = "Average number of one-on-one meetings per month", y = NULL,
       caption = paste("Bands show 50%, 80% and 95% credible intervals, darkest to lightest.",
                       "The hierarchical model averages the four units equally.",
                       "Observed frequencies differ by unit and reach 5.2 meetings overall.",
                       note,
                       sep = "\n")) +
  style + theme(panel.spacing = grid::unit(20, "pt"))

```

![The pooled model predicts less favorable feedback at higher meeting frequencies. The hierarchical model predicts more on average across units, with wider uncertainty. Divergent transitions may bias the intervals.](./multilevel-modeling/unnamed-chunk-3-1.png)

Without the use of the hierarchical model (and/or a careful post-hoc visual check of alternative explanations), we would reach a completely opposite (and incorrect) conclusion about the relationship between the number of 1:1s and perceived support from the line manager (a phenomenon known as [Simpson’s paradox](https://en.wikipedia.org/wiki/Simpson%27s_paradox)). In this particular case, it is relatively easy to recognize that something may be wrong, but the situation is not always so obvious and intuitive. In these other cases, it is advantageous to have some tool at hand to compensate for our imperfect intuition and limited knowledge and imagination. Hierarchical models are one such tool.  

If you don't already have it in your analytics toolbox, be sure to give it a try. If you work with [R](https://www.r-project.org/), you can use the [lme4](https://cran.r-project.org/web/packages/lme4/index.html) or [brms](https://cran.r-project.org/web/packages/brms/index.html) packages to implement it. In a [Python environment](https://www.python.org/), you can use the [statsmodels](https://www.statsmodels.org/stable/index.html) or [PyMC3](https://docs.pymc.io/en/v3/index.html) libraries to do this. And if you're more used to drag-and-drop tools, then [JASP](https://jasp-stats.org/) or [jamovi](https://www.jamovi.org/) (both open-source alternatives to [SPSS](https://www.ibm.com/analytics/spss-statistics-software)) will give you access to various mixed models through an easy-to-use graphical interface.

For an accessible discussion of this topic in the context of people analytics, including other useful tools for working with hierarchical data, see also the excellent articles by [Paul van der Laken](https://www.linkedin.com/in/paulvanderlaken/), [John Lipinski](https://www.linkedin.com/in/john-lipinski-ph-d-99723814/), and [Max Blumberg](https://www.linkedin.com/in/maxblumberg/):

* [Simpson’s Paradox: Two HR examples with R code.](https://paulvanderlaken.com/2017/09/27/simpsons-paradox-two-hr-examples-with-r-code/)
* [How to Avoid Aggregation Errors and Simpson’s Paradox in HR Analytics: Part 1](https://hranalytics101.com/how-to-avoid-aggregation-errors-and-simpsons-paradox-in-hr-analytics-part-1/)
* [How to Avoid Aggregation Errors and Simpson’s Paradox in HR Analytics: Part 2](https://hranalytics101.com/how-to-avoid-aggregation-errors-and-simpsons-paradox-in-hr-analytics-part-2/)
* [Why People Analytics should NOT be using regression to predict team outcomes](https://www.linkedin.com/pulse/why-peopleanalytics-should-using-regression-predict-team-max-blumberg/)

<!-- RELATED:BEGIN -->
## Related notes
- [[mixed-level-ml|Beyond the “flat Earth”]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
- [[cross-lagged-panel-modeling|Getting (more) causal insights from employee survey data (without an RCT)]]
- [[latent-class-analysis|Latent Class Analysis of responses from employee surveys]]
- [[value-added-modeling|Goals saved above expected… for managers?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2022-09-17-multilevel-modeling/) on my blog.
