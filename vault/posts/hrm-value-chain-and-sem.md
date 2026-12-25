---
title: HRM value chain and structural equation modeling - Moneyball case
description: What's the link between the HRM value chain and structural equation modeling? Let’s check it out.
date: '2023-02-08'
tags:
- hr-management
- structural-equation-modeling
- business-outcomes
- bayesian-statistics
- people-analytics-practice
- r
original: https://blog-about-people-analytics.netlify.app/posts/2023-02-08-hrm-value-chain-and-sem/
---

As the economy cooled, more posts started appearing in my social bubble about how people analytics can prove its value, justify its existence, and increase its resilience to layoffs.

One of the often-mentioned conceptual tools in this context is the **HRM value chain** which shows how people processes lead to achieving companies’ desired business outcomes. There are more versions of this tool, e.g. one from [Jaap Paauwe and Ray Richardson](https://www.tandfonline.com/doi/abs/10.1080/095851997341621?journalCode=rijh20) or another one from [Max Blumberg](https://www.hrzone.com/lead/strategy/why-hr-needs-to-up-its-game-in-strategic-people-analytics), but what they have in common is a kind of causal flow from HRM activities to HRM outcomes to business outcomes.

![](./hrm-value-chain-and-sem/hrmValueChain1.png)
*Example of the HRM value chain model from [Paauwe & Richardson (1997)](https://www.tandfonline.com/doi/abs/10.1080/095851997341621?journalCode=rijh20).*

<br />

![](./hrm-value-chain-and-sem/hrmValueChain2.png)
*Example of the HRM value chain model from [Blumberg (2018)](https://www.hrzone.com/lead/strategy/why-hr-needs-to-up-its-game-in-strategic-people-analytics).*

However, as potentially useful as this metaphor of the organization as a kind of "machine" with certain inputs, processes, and outputs is, it is still only a conceptual tool that may or may not correspond to the reality of a particular organization.  

In this regard, it may help if we try to operationalize this metaphor. In this effort, **[structural equation modeling](https://en.wikipedia.org/wiki/Structural_equation_modeling)** can be very handy, as it allows us to formalize our ideas about the relationships between several different variables and to assess the extent to which these ideas are consistent with the available data. After all, no one wants to make decisions based on false assumptions.  

To illustrate this with a more tangible example, let’s use [sabermetric](https://en.wikipedia.org/wiki/Sabermetrics) data from the famous **[Moneyball](https://en.wikipedia.org/wiki/Moneyball)** case and let’s try to formally model the [Oakland A's](https://en.wikipedia.org/wiki/Oakland_Athletics) (OAK) as a “machine” that produces playoffs by trying to win more games or score more points than opposing teams, using inputs in the form of players' ability to play well at bat and in the field.

Based on our expert knowledge of the game of baseball, our working hypotheses, and the results of some previous analyses, we can construct a conceptual model of how a baseball team functions, as outlined below.

![](./hrm-value-chain-and-sem/conceptualModel.png)
*Conceptual model of how a baseball team works.*

The diagram shows clearly how this “machine” works: Its outputs are qualifications for the playoffs, which it achieves by trying to win more games or score more points than the opposing teams; to do this, it uses inputs in the form of the players' ability to play well at bat and in the field; the inputs affecting the “machine's” operation are also the similar abilities of the opposing teams' players. This is, of course, a very simplistic causal model of how the OAK team operates, but as the famous statistical aphorism states, [all models are wrong, but some are useful](https://en.wikipedia.org/wiki/All_models_are_wrong).

However incomplete our models of how an organization works will always be, it is essential to check that these models sufficiently reflect reality as conveyed by the available data. Only after such an assessment of the plausibility of the model it is reasonable to base further, e.g. hiring or L&D decisions on it. And, as hinted at the beginning of this post, we will use the statistical method of structural equation modeling to do this. So let's apply this method to our model of the OAK and test its plausibility.

We will use data from a publicly available [database of MLB historical statistics](https://drive.google.com/file/d/0B5YUO0Asd9KfMG1UaXpEVjJqQWc/view). Specifically, we will use the following variables:

* qualification for the playoffs in a given season (*Playoffs*),
* number of wins in a given season (*W*),
* number of points won in a given season (*RS*),
* number of points lost in a given season (*RA*),
* average frequency with which a player reaches base per plate appearance in a given season (*OBP* - On-Base Percentage) and analogous statistics for opponent teams (*OOBP*),
* average number of bases players earn per at bat in a given season (*SLG* - Slugging Percentage) and analogous statistics for opponent teams (*OSLG*).

In terms of time, we will work with data from the years 1996-2001, which precede 2002, when the story of Moneyball mostly takes place.

```r
# uploading set of libraries for data manipulation and visualization
library(tidyverse)

# uploading data
baseball <- readr::read_csv("./baseball.csv")

# filtering data used for the analysis
myData <- baseball %>%
  dplyr::filter(
    Year < 2002, 
    Year > 1995
    ) %>%
  dplyr::select(Team, OBP, SLG, OOBP, OSLG, RS, RA, W, Playoffs)

# user-friendly table with data used for the analysis
DT::datatable(
  myData,
  class = 'cell-border stripe', 
  filter = 'top',
  extensions = 'Buttons',
  fillContainer = FALSE,
  rownames= FALSE,
  options = list(
    pageLength = 5, 
    autoWidth = TRUE,
    dom = 'Bfrtip',
    buttons = c('copy'), 
    scrollX = TRUE, 
    selection="multiple"
  )
)


```

<div class="data-table-preview"><p>Showing 20 of 176 rows and all 9 columns. <a href="https://blog-about-people-analytics.netlify.app/posts/2023-02-08-hrm-value-chain-and-sem/">View the full interactive table in the original post</a>.</p><div style="overflow-x:auto;max-width:100%"><table><thead><tr><th>Team</th><th>OBP</th><th>SLG</th><th>OOBP</th><th>OSLG</th><th>RS</th><th>RA</th><th>W</th><th>Playoffs</th></tr></thead><tbody><tr><td>ANA</td><td>0.327</td><td>0.405</td><td>0.331</td><td>0.412</td><td>691</td><td>730</td><td>75</td><td>0</td></tr><tr><td>ARI</td><td>0.341</td><td>0.442</td><td>0.311</td><td>0.404</td><td>818</td><td>677</td><td>92</td><td>1</td></tr><tr><td>ATL</td><td>0.324</td><td>0.412</td><td>0.314</td><td>0.384</td><td>729</td><td>643</td><td>88</td><td>1</td></tr><tr><td>BAL</td><td>0.319</td><td>0.38</td><td>0.337</td><td>0.439</td><td>687</td><td>829</td><td>63</td><td>0</td></tr><tr><td>BOS</td><td>0.334</td><td>0.439</td><td>0.329</td><td>0.393</td><td>772</td><td>745</td><td>82</td><td>0</td></tr><tr><td>CHC</td><td>0.336</td><td>0.43</td><td>0.321</td><td>0.398</td><td>777</td><td>701</td><td>88</td><td>0</td></tr><tr><td>CHW</td><td>0.334</td><td>0.451</td><td>0.334</td><td>0.427</td><td>798</td><td>795</td><td>83</td><td>0</td></tr><tr><td>CIN</td><td>0.324</td><td>0.419</td><td>0.341</td><td>0.455</td><td>735</td><td>850</td><td>66</td><td>0</td></tr><tr><td>CLE</td><td>0.35</td><td>0.458</td><td>0.341</td><td>0.417</td><td>897</td><td>821</td><td>91</td><td>1</td></tr><tr><td>COL</td><td>0.354</td><td>0.483</td><td>0.35</td><td>0.48</td><td>923</td><td>906</td><td>73</td><td>0</td></tr><tr><td>DET</td><td>0.32</td><td>0.409</td><td>0.357</td><td>0.461</td><td>724</td><td>876</td><td>66</td><td>0</td></tr><tr><td>FLA</td><td>0.326</td><td>0.423</td><td>0.338</td><td>0.411</td><td>742</td><td>744</td><td>76</td><td>0</td></tr><tr><td>HOU</td><td>0.347</td><td>0.451</td><td>0.325</td><td>0.437</td><td>847</td><td>769</td><td>93</td><td>1</td></tr><tr><td>KCR</td><td>0.318</td><td>0.409</td><td>0.348</td><td>0.45</td><td>729</td><td>858</td><td>65</td><td>0</td></tr><tr><td>LAD</td><td>0.323</td><td>0.425</td><td>0.323</td><td>0.411</td><td>758</td><td>744</td><td>86</td><td>0</td></tr><tr><td>MIL</td><td>0.319</td><td>0.426</td><td>0.35</td><td>0.44</td><td>740</td><td>806</td><td>68</td><td>0</td></tr><tr><td>MIN</td><td>0.337</td><td>0.433</td><td>0.325</td><td>0.437</td><td>771</td><td>766</td><td>85</td><td>0</td></tr><tr><td>MON</td><td>0.319</td><td>0.396</td><td>0.339</td><td>0.441</td><td>670</td><td>812</td><td>68</td><td>0</td></tr><tr><td>NYM</td><td>0.323</td><td>0.387</td><td>0.314</td><td>0.419</td><td>642</td><td>713</td><td>82</td><td>0</td></tr><tr><td>NYY</td><td>0.334</td><td>0.435</td><td>0.318</td><td>0.398</td><td>804</td><td>713</td><td>95</td><td>1</td></tr></tbody></table></div></div>


Now let's define a formal model of the OAK and fit it to the data using the [brms R package](https://cran.r-project.org/web/packages/brms/index.html) which allows us to make inferences about the model parameters within a [Bayesian inferential framework](https://nyu-cdsc.github.io/learningr/assets/kruschke_bayesian_in_R.pdf). Specifically, we will build and fit a so-called [path analysis](https://en.wikipedia.org/wiki/Path_analysis_(statistics)) model, which is a special type of structural equation modeling used to describe directed dependencies among a set of variables. Given that we have data for a group of the same teams over several seasons, we must also incorporate the hierarchical nature of the data into the model.

```r
# uploading libraries for fitting Bayesian generalized (non-)linear multivariate multilevel models using Stan for full Bayesian inference
library(brms)
library(cmdstanr)

# specifying individual parts of the SEM (without modeling the correlation between response variables and using Student's t distribution instead of the Gaussian distribution to make the model more robust)
a <- brms::bf(W ~ 1 + RS + RA + (1 + RS + RA | Team), family = student())
b <- brms::bf(RA ~ 1 + OOBP + OSLG + (1 + OOBP + OSLG | Team), family = student())
c <- brms::bf(RS ~ 1 + OBP + SLG + (1 + OBP + SLG | Team), family = student())
d <- brms::bf(Playoffs ~ 1 + W + (1 + W | Team), family = bernoulli())

# fitting the model
fit <- brms::brm(
  a + b + c + d + set_rescor(FALSE),
  data = myData,
  iter = 3500,
  chains = 3,
  warmup = 1000,
  control = list(adapt_delta = 0.97, max_treedepth = 12),
  thin = 1,
  seed = 123,
  cores = 5,
  backend = "cmdstanr",
  refresh = 0,
  silent = 2
  )

# checking MCMC convergence
# plot(fit)
# summary(fit)

```

After verifying that the mechanics of the MCMC algorithm work well (not shown here for brevity reasons), we should also verify how well the model fits the data by using the posterior predictive check for each of the observed response variables in our model.

```r
library(patchwork)
ink <- "#182F3B"
teal <- "#006D59"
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

# Compare each response with 100 replicated datasets of the same size.
set.seed(123)
observed <- drop_na(myData)
replicate_response <- function(response) {
  brms::posterior_predict(fit, resp = response, ndraws = 100)
}

# For a binary outcome compare counts, not smoothed densities.
playoffs <- tibble(teams = rowSums(replicate_response("Playoffs")))
playoff_plot <- ggplot(playoffs, aes(teams)) +
  geom_bar(fill = "#9AB6C6") +
  scale_x_continuous(breaks = seq(16, 32, 2)) +
  geom_vline(xintercept = sum(observed$Playoffs), colour = ink, linewidth = 1.1) +
  labs(title = "Playoff berths  ·  24 observed", x = "Teams qualifying", y = "Replications") +
  style + theme(plot.title = element_text(size = 13))

# For wins and runs show the cumulative share at or below each value.
check_distribution <- function(response, title) {
  sims <- replicate_response(response)
  draws <- tibble(value = as.vector(sims), draw = rep(1:nrow(sims), ncol(sims)))
  ggplot(draws, aes(value)) +
    stat_ecdf(aes(group = draw), colour = "#789DB2", alpha = .18, linewidth = .45) +
    stat_ecdf(data = observed, aes(x = .data[[response]]),
              colour = ink, linewidth = 1) +
    scale_x_continuous(breaks = scales::breaks_pretty(3)) +
    scale_y_continuous(labels = scales::label_percent(), breaks = c(0, .5, 1)) +
    labs(title = title, x = NULL, y = "Cumulative share") +
    style + theme(plot.title = element_text(size = 13))
}

wins <- check_distribution("W", "Wins")
scored <- check_distribution("RS", "Runs scored")
allowed <- check_distribution("RA", "Runs allowed")

(playoff_plot + wins) / (scored + allowed) +
  plot_annotation(
    title = "How well does the model reproduce the data?",
    subtitle = "90 complete team-seasons  ·  Dark lines show observed results.\nLight bars and lines show 100 simulations from the fitted model.",
    theme = style
  )

```

![Observed outcomes compared with simulated seasons from the fitted model for playoff qualification, wins, runs scored and runs allowed.](./hrm-value-chain-and-sem/unnamed-chunk-3-1.png)

As you can see, the model fits the data pretty well. Now we can look at the coefficients in the individual parts of the model. All of them show non-zero values and are in directions that are consistent with our expectations embodied in our conceptual model, i.e., all are positive except for the coefficient of the *RA* variable (number of points lost) as a predictor of the number of games won (*W*). These results thus give us greater confidence in following our conceptual model of team functioning when making decisions about allocating our limited resources.

```r
# Keep each coefficient on its original scale.
b <- brms::fixef(fit, robust = TRUE, probs = c(.025, .975))
interval_plot <- function(terms, labels, title, digits) {
  estimates <- tibble(
    term = factor(labels, levels = rev(labels)),
    median = b[terms, 1], low = b[terms, 3], high = b[terms, 4]
  )
  fmt <- scales::label_number(accuracy = 10^(-digits), big.mark = ",")
  limits <- range(0, estimates$low, estimates$high)
  right <- limits[2] + .10 * diff(limits)
  ticks <- scales::breaks_pretty(4)(limits)
  ticks <- ticks[ticks >= limits[1] & ticks <= limits[2]]
  ggplot(estimates, aes(median, term)) +
    geom_vline(xintercept = 0, linewidth = .55, colour = slate) +
    geom_segment(aes(x = low, xend = high, yend = term), colour = "#155D73",
                 linewidth = 1.3) +
    geom_point(colour = "#155D73", size = 3.5) +
    geom_text(aes(x = right, label = paste0(fmt(median), "  [", fmt(low),
                                              ", ", fmt(high), "]")),
              hjust = 0, size = 4, colour = ink) +
    scale_x_continuous(breaks = ticks,
                       labels = scales::label_number(big.mark = ","), expand = expansion(mult = c(.05, .72))) +
    labs(title = title, x = NULL, y = NULL) +
    style + theme(plot.title = element_text(size = 13),
                  panel.grid.major.y = element_blank())
}

batting <- interval_plot(
  c("RS_OBP", "RS_SLG", "RA_OOBP", "RA_OSLG"),
  c("OBP → RS", "SLG → RS", "OOBP → RA", "OSLG → RA"),
  "Runs scored or allowed per 1.00 increase in a batting statistic", 0)
games <- interval_plot(c("W_RS", "W_RA"), c("RS → W", "RA → W"),
                       "Wins per additional run scored or allowed", 3)
berth <- interval_plot("Playoffs_W", "W → Playoffs",
                       "Change in playoff log odds per additional win", 2)

batting / games / berth +
  plot_layout(heights = c(4, 2, 1.2)) +
  plot_annotation(
    title = "How the seven links in the model compare",
    subtitle = "Population-level coefficients  ·  Median and 95% credible interval",
    caption = "Each section uses a different scale. The vertical line marks zero.",
    theme = style
  )

```

![Population-level coefficients and 95% credible intervals for seven relationships. Runs allowed are negatively associated with wins. The other six median estimates are positive.](./hrm-value-chain-and-sem/unnamed-chunk-4-1.png)

```r
# summary of the fitted model  
summary(fit)

```

However, the main advantage of such a formalized model is that we can now make specific predictions or simulations that will help us make more granular decisions about where and how much to invest our limited resources, e.g. in terms of hiring and/or L&D activities. For example, we know from the available data that teams need to win approximately 95 games to have a high chance of making the playoffs - see the two graphs below.

```r
seasons <- myData %>%
  mutate(result = if_else(Playoffs == 1, "Qualified", "Missed out")) %>%
  group_by(result, W) %>%
  mutate(row = row_number()) %>%
  ungroup()

ggplot(seasons, aes(W, row)) +
  geom_tile(aes(fill = result), width = .87, height = .85) +
  scale_fill_manual(values = c("Qualified" = teal, "Missed out" = slate),
                    guide = "none") +
  facet_wrap(~result, ncol = 1,
    labeller = as_labeller(c("Missed out" = "Missed the playoffs (128)",
                             "Qualified" = "Made the playoffs (48)"))) +
  geom_text(data = filter(seasons, W >= 95, Playoffs == 0),
            label = "Cincinnati, 1999  ·  96 wins", nudge_y = 1.8,
            hjust = .12, colour = ink, size = 4) +
  scale_x_continuous(breaks = c(seq(50, 90, 10), 95, 100, 110, 120),
                     limits = c(49, 121), expand = c(0, 0)) +
  labs(title = "Only one team missed out with 95 or more wins",
       subtitle = "MLB, 1996–2001  ·  Each tile represents one team in one season.",
       x = "Regular-season wins", y = NULL) +
  style +
  theme(axis.text.y = element_blank(), panel.grid.major.y = element_blank(),
        panel.spacing = grid::unit(12, "pt"))

```

![Among 176 team-seasons from 1996 to 2001, 48 ended in a playoff berth. Cincinnati missed the playoffs in 1999 despite winning 96 games.](./hrm-value-chain-and-sem/unnamed-chunk-6-1.png)



```r
# Keep the original 21 bins but label them in whole wins.
bins <- cut(myData$W, breaks = 21, include.lowest = TRUE)
ranges <- tibble(W = seq(min(myData$W), max(myData$W))) %>%
  mutate(bin = cut(W, breaks = 21, include.lowest = TRUE)) %>%
  group_by(bin) %>%
  summarise(range = paste0(min(W), "–", max(W)), .groups = "drop")

rates <- myData %>%
  mutate(bin = bins) %>%
  group_by(bin, .drop = FALSE) %>%
  summarise(total = n(), made = sum(Playoffs), .groups = "drop") %>%
  left_join(ranges, by = "bin") %>%
  mutate(share = made / total,
         label = if_else(total == 0, "No data", paste(made, "of", total)),
         range = fct_rev(fct_inorder(range)))

ggplot(rates, aes(share, range)) +
  geom_col(data = filter(rates, total > 0),
           fill = teal, width = .64) +
  geom_point(data = filter(rates, total > 0, made == 0),
             shape = 1, size = 2.4, colour = slate) +
  geom_text(aes(x = 1.055, label = label), hjust = 0, colour = ink, size = 4.2) +
  scale_y_discrete(limits = levels(rates$range)) +
  scale_x_continuous(limits = c(-.02, 1.28), breaks = seq(0, 1, .25),
                     labels = scales::label_percent(), expand = c(0, 0)) +
  labs(title = "Playoff berths became common near 90 wins",
       subtitle = "MLB, 1996–2001  ·  Qualifiers out of all team-seasons in each range.",
       x = "Share reaching the playoffs", y = "Regular-season wins",
       caption = "Open circles mark a 0% share. Each team is counted once per season.") +
  style + theme(panel.grid.major.y = element_blank())

```

![Playoff shares by win range, with counts for each group. All teams with at least 98 wins qualified, but the highest ranges have very few observations.](./hrm-value-chain-and-sem/unnamed-chunk-7-1.png)


Considering the last known OAK performance statistics from 2001, what number of games can OAK expect to win and what is the likelihood of making the playoffs next year? Let's plug the 2001 OAK numbers into the model and check the prediction including all uncertainties.

```r
# Generate the same posterior predictions using Oakland's 2001 statistics.
set.seed(123)
oak2001 <- baseball %>% filter(Year == 2001, Team == "OAK")
wp <- brms::posterior_predict(fit, resp = "W", newdata = oak2001)
realNWins <- baseball %>% filter(Year == 2002, Team == "OAK") %>% pull(W)

# Place the two central prediction intervals on separate lines.
intervals <- tibble(
  level = c("80%", "95%"), y = c(-.14, -.31),
  low = quantile(wp, c(.10, .025)), high = quantile(wp, c(.90, .975))
)
curve <- density(as.numeric(wp))
distribution <- tibble(wins = curve$x, height = curve$y / max(curve$y))

ggplot(distribution, aes(wins, height)) +
  geom_area(fill = "#BEDDEA") +
  geom_line(colour = "#155D73", linewidth = .85) +
  annotate("segment", x = 95, xend = 95, y = -.38, yend = 1.06,
           linetype = "dashed", colour = slate) +
  annotate("text", x = 94.5, y = .94, label = "Target  95", hjust = 1,
           size = 4.2, colour = slate) +
  annotate("segment", x = realNWins, xend = realNWins, y = 0, yend = 1.08,
           linewidth = 1, colour = ink) +
  annotate("text", x = realNWins - .5, y = 1.12, hjust = 1, size = 4.4,
           label = paste("Actual ", realNWins), fontface = "bold", colour = ink) +
  geom_segment(data = intervals, aes(x = low, xend = high, y = y, yend = y),
               linewidth = 2, colour = "#155D73") +
  geom_text(data = intervals, aes(x = 94, y = y, label = level),
            hjust = 1, colour = ink, size = 4.1) +
  geom_text(data = intervals, aes(x = high + .6, y = y,
              label = sprintf("%.1f–%.1f", low, high)),
            hjust = 0, colour = "#155D73", size = 4) +
  scale_x_continuous(breaks = seq(80, 140, 5)) +
  coord_cartesian(xlim = c(85, 125)) +
  labs(title = "Oakland won 103 games in 2002",
       subtitle = "Using Oakland’s 2001 results  ·  Detail from 85 to 125 wins.",
       x = "Regular-season wins", y = NULL,
       caption = "Horizontal bars show the central 80% and 95% prediction intervals.") +
  style + theme(axis.text.y = element_blank(), panel.grid.major.y = element_blank())

```

![Predictive distribution of Oakland wins in 2002 using 2001 inputs, with central 80% and 95% prediction intervals. The team won 103 games.](./hrm-value-chain-and-sem/unnamed-chunk-8-1.png)

We can see that the 95% probability interval of the predicted number of games won by the OAK in 2002 is safely above the 95-point threshold. And when we compare the prediction to the 2002 reality, we see that they are pretty close. Also, the projected probability of OAK advancing to the playoffs is very high, which is consistent with the fact that OAK successfully qualified for the playoffs in 2002.

```r
# prediction of OAK making the playoffs in 2002 using OAK's statistics from 2001 as input 
set.seed(123)
predict(
  fit, 
  resp = "Playoffs", 
  newdata = baseball %>% dplyr::filter(Year == 2001, Team == "OAK") %>% dplyr::select(Team, RS, RA, W, Playoffs, OBP, SLG, OOBP, OSLG),
  probs = c(0.025, 0.5, 0.975)
)

```

Based on this information, we may conclude that there is no urgent need to invest heavily now in increasing the current quality of the team's play at bat and in the field (variables *OBP* and *SLG*), assuming that the opposing teams do not significantly increase the quality of their play next year (variables *OOBP* and *OSLG*). Using the model, we can also obtain a specific range of the quality of the OAK’s play at bat and in the field that would still allow it to reach at least 95 games won. Such information could be useful, for example, in deciding which players can be safely traded without having a detrimental effect on the likelihood of making the playoffs.

```r
# Use the original 20 by 20 grid, spanning three standard deviations
# either side of Oakland's 1996–2001 averages.
plausible <- function(x) {
  seq(mean(x) - 3 * sd(x), mean(x) + 3 * sd(x), length.out = 20)
}
oak <- filter(myData, Team == "OAK")
simDf <- expand.grid(OBP = plausible(oak$OBP), SLG = plausible(oak$SLG))
simDf$Team <- "OAK"

# Feed predicted runs into the wins model. Hold runs allowed fixed.
set.seed(123)
simDf$RS <- predict(fit, resp = "RS", newdata = simDf)[, "Estimate"]
simDf$RA <- oak2001$RA
simDf$W <- predict(fit, resp = "W", newdata = simDf)[, "Estimate"]

ggplot(simDf, aes(OBP, SLG)) +
  geom_tile(aes(fill = W)) +
  geom_contour(aes(z = W), breaks = 95, colour = ink, linewidth = 1.1) +
  scale_fill_gradient2(low = "#AB5216", mid = "#FBF9ED", high = teal,
                       midpoint = 95, breaks = seq(85, 120, 5), name = "Predicted wins",
                       guide = guide_colourbar(barwidth = grid::unit(3.2, "in"))) +
  scale_x_continuous(expand = c(0, 0), breaks = seq(.30, .40, .01)) +
  scale_y_continuous(expand = c(0, 0), breaks = seq(.32, .56, .04)) +
  labs(title = "What would it take for Oakland to win 95 games?",
       subtitle = "2002 scenarios  ·  The line marks 95 predicted wins. Higher values lie above it.",
       x = "On-base percentage (OBP)", y = "Slugging percentage (SLG)",
       caption = "Each tile shows a model average with runs allowed held at the 2001 level.") +
  style + theme(legend.position = "bottom", panel.grid = element_blank())

```

![Model scenarios for Oakland with runs allowed held at the 2001 level. The contour marks combinations of on-base and slugging percentages associated with 95 expected wins.](./hrm-value-chain-and-sem/unnamed-chunk-10-1.png)

As many of you know, thanks to similar analyses, the OAK management began to select players for their team who, although they did not meet the traditional criteria by which scouts judged the quality of baseball players, exhibited exactly those characteristics that, according to conducted analyses, predicted the number of points won and lost, and thus the likelihood of advancing to the playoffs, which was the management's main goal. Because competing teams underestimated the importance of these player statistics and overestimated other, less important variables (e.g., batting average), OAK management was able to purchase players relatively inexpensively who enabled them to achieve their goals. As a result, the OAK won 20 more games per season than similarly "poor" teams and about the same number of games as 2 to 3 times richer competition. The power of data in practice!

```r
# Lahman database: total player salaries and wins by team and season.
salaries <- read_csv("salaries.csv")
teams <- read_csv("teams.csv")
clubs <- salaries %>%
  filter(between(yearID, 1998, 2001)) %>%
  group_by(yearID, teamID) %>%
  summarise(payroll = sum(salary) / 1e6, .groups = "drop") %>%
  left_join(dplyr::select(teams, yearID, teamID, W), by = c("yearID", "teamID")) %>%
  group_by(teamID) %>%
  summarise(payroll = mean(payroll), wins = mean(W), .groups = "drop")

oak <- filter(clubs, teamID == "OAK")
labels <- clubs %>%
  filter(teamID %in% c("BOS", "FLO", "NYA")) %>%
  mutate(name = recode(teamID, BOS = "Boston", FLO = "Marlins", NYA = "Yankees"),
         x = if_else(teamID == "BOS", payroll + 6.5, payroll),
         y = wins + case_when(teamID == "FLO" ~ -2.2, teamID == "NYA" ~ 2.3,
                              TRUE ~ 0))

ggplot(clubs, aes(payroll, wins)) +
  geom_point(shape = 21, fill = slate, colour = "white", size = 3.2) +
  geom_point(data = oak, shape = 23, fill = teal, colour = "white",
             stroke = 1, size = 5.2) +
  geom_text(data = oak, label = "Oakland", nudge_y = 2.5,
            fontface = "bold", colour = teal, size = 4.7) +
  geom_text(data = labels, aes(x, y, label = name), colour = ink, size = 4.2) +
  scale_y_continuous(breaks = seq(65, 100, 5), limits = c(64, 103),
                     expand = c(0, 0)) +
  scale_x_continuous(breaks = seq(20, 90, 10),
                     expand = expansion(mult = c(.13, .105))) +
  labs(title = "Oakland kept pace with Boston on a smaller payroll",
       subtitle = "MLB, 1998–2001  ·  Season averages for 30 teams",
       x = "Annual player payroll (millions of US dollars)",
       y = "Regular-season wins",
       caption = "Source: Lahman Baseball Database  ·  Payrolls in nominal dollars.") +
  style

```

![Average season, 1998 to 2001. Oakland won 88.5 games on a payroll of 27.9 million dollars, close to Boston’s 88.25 wins on 77.1 million. The Marlins averaged 68.25 wins on a similar payroll to Oakland.](./hrm-value-chain-and-sem/unnamed-chunk-11-1.png)

Finally, let's breathe some life into the dry numbers by watching a short clip from the [Moneyball film](https://www.imdb.com/title/tt1210166/), which nicely summarizes some of the ideas presented in this blog post.

<video src="./hrm-value-chain-and-sem/MoneyballClip1.mp4" controls preload></video>

<!-- RELATED:BEGIN -->
## Related notes
- [[moneyball-v-hr-od-hr-analytiky-ke-sportovn-analytice-a-zpt|Moneyball v HR]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
- [[multilevel-modeling|Multilevel modeling in people analytics]]
- [[bayesian-simulation|Harnessing Bayesian analysis for business process simulation]]
- [[the-triple-filter-test|The Triple-Filter Test: How to prioritize HR interventions with panel data]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-02-08-hrm-value-chain-and-sem/) on my blog.
