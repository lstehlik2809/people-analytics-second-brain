---
title: Employee commitment over time & regression to the mean
description: A nice illustration of the regression to the mean phenomenon in the space of people analytics.
date: '2023-05-10'
tags:
- statistics
- critical-thinking
- simulation
- engagement-and-satisfaction
- r
original: https://blog-about-people-analytics.netlify.app/posts/2023-05-10-regression-to-the-mean/
---

A vendor specializing in employee engagement measurements recently [presented their findings](https://www.cultureamp.com/blog/company-layoffs-myths) that companies with the highest and lowest levels of commitment prior to a layoff compared to the benchmark, experienced the largest decreases and largest increases in commitment post-layoff, respectively. They post-hoc-hypothesized that highly committed employees feel especially hurt and betrayed when layoffs occur.

However, when a similar pattern emerges, a warning light should always flash that regression to the mean (RTM) might actually be behind it. When a variable is imperfectly correlated with another variable, extreme values tend to gravitate towards the mean in subsequent measurements, which can make natural variations in repeated data appear like genuine change.

This doesn't mean that RTM was the sole factor in the aforementioned case. However, to know better, it's necessary to control for it.

What follows is a simple simulation to illustrate how the reported finding could occur purely or partially due to RTM, and how one might control for it.

First, let's create correlated employee commitment observations per company from time 1 (T1) and time 2 (T2).

```r
# uploading necessary libraries
library(tidyverse)

set.seed(1) # seed for reproducibility
n <- 2000 # number of observations
T1 <- rnorm(n) # generating observations at time 1
T2 <- 0.7*T1 + rnorm(n)*sqrt(1-0.7^2) # generating correlated observations at time 2

# cor(T1, T2) # checking the correlation

df <- data.frame(T1=T1, T2=T2) # putting created variables into dataframe

```

We also need a benchmark for T1 so that we can calculate the difference between T1 values and T1 benchmark. In addition, we also need to calculate the difference between T2 and T1.     

```r
# computing benchmark for pre-layoff period (T1)
benchmark <- df %>%
  dplyr::summarise(
    benchmark = mean(T1)
  ) %>%
  dplyr::pull(benchmark)

# computing differences between T2 and T1 and between T1 and T1 benchmark (average)
df <- df %>%
  dplyr::mutate(
    timeDiff = T2-T1,
    benchmarkDiff = T1-benchmark
  )

```

Then all we have to do is randomly assign individual observations to the group of companies that made layoffs and those that did not.

```r
# assigning each observation randomly one of two labels - Layoffs/NoLayoffs 
df1 <- df %>%
  dplyr::mutate(
    Layoffs = sample(c("Layoffs", "NoLayoffs"), size = n(), replace = TRUE, prob = c(0.15, 0.85))
  )

```

Now we can contrast the differences between T1 values and T1 benchmark on the one hand and the differences between T2 and T1 on the other. As we can see in the chart below, the pattern matches well with the originally reported finding
- companies with the highest and lowest levels of commitment prior to a layoff compared to the benchmark, experienced the largest decreases and largest increases in commitment post-layoff, respectively, but now purely as a result of RTM.      

```r
# Use the random assignment and the full-sample T1 mean calculated above.
layoffs <- filter(df1, Layoffs == "Layoffs")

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

ggplot(layoffs, aes(benchmarkDiff, timeDiff)) +
  geom_vline(xintercept = 0, colour = slate, linewidth = 0.65) +
  geom_hline(yintercept = 0, colour = ink, linewidth = 0.65) +
  geom_point(size = 2.3, colour = petrol, alpha = 0.62) +
  geom_smooth(method = "lm", formula = y ~ x, se = FALSE,
              colour = rust, linewidth = 1.15) +
  annotate("text", x = c(-1.45, 2.05), y = 2.57,
           label = c("Below T1 mean", "Above T1 mean"),
           size = 4.3, colour = ink, fontface = "bold") +
  annotate("text", x = 4.1, y = c(1.9, -2.35), hjust = 1,
           label = c("Increase", "Decrease"), size = 4.3, colour = ink) +
  scale_x_continuous(breaks = -2:4, limits = c(-2.85, 4.1)) +
  scale_y_continuous(breaks = -2:2, limits = c(-2.75, 2.85)) +
  labs(title = "Regression to the mean in a layoff simulation",
       subtitle = sprintf("Of %d companies, %d were randomly assigned to the layoff group.\nEach dot is one of those companies. The line shows the linear fit.",
                          nrow(df1), nrow(layoffs)),
       x = "Initial commitment relative to the overall mean at T1",
       y = "Change in commitment (T2 − T1)",
       caption = "Higher initial commitment tends to predict a larger drop, even though\nlayoffs have no effect in this simulation.") +
  style + theme(panel.grid.major.x = element_blank())

```

![In the simulation, 308 randomly selected companies show a negative slope. The vertical line marks the T1 mean across all 2,000 companies. The horizontal line marks no change.](./regression-to-the-mean/unnamed-chunk-4-1.png)

In general, in order to make a valid estimate of the effect of layoffs on employee commitment when RTM is at play, we need to control for its effect. [One way to do this](https://academic.oup.com/ije/article/34/1/215/638499) is to include the difference between T1 values and T1 benchmark in the linear regression model as illustrated below.

```r
# modeling T2 while controlling for the effect of regression to the mean
model1 <- glm(T2 ~ benchmarkDiff + Layoffs, family = gaussian(link = "identity"), data = df1)
summary(model1)

```

It is clear from the estimated model that there is not much evidence in favor of the existence of a layoff effect, which should not be surprising since individual observations were purely randomly assigned to groups of companies with and without layoffs. However, when we adjusted the data to better reflect the hypothesized causal mechanism behind the observed pattern, the effect of layoffs was detected as statistically significant.

```r
# creating a new dataset that better reflects the hypothesized causal mechanism behind the observed pattern
df2 <- df %>%
  dplyr::rowwise() %>%
  dplyr::mutate(
    Layoffs = sample(c("Layoffs", "NoLayoffs"), size = 1, replace = TRUE, prob = c(0.15, 0.85)),
    T2 = ifelse(Layoffs == "Layoffs" & T1 >= 0.5, T2 - runif(min = 0.3, max = 1.5, n = 1), T2),
    T2 = ifelse(Layoffs == "Layoffs" & T1 <= -0.5 , T2 - runif(min = -0.75, max = 0.2, n = 1), T2)
  ) %>%
  dplyr::ungroup() %>%
  dplyr::mutate(timeDiff = T2-T1) # recomputing timeDiff

# modeling T2 while controlling for the effect of regression to the mean
model2 <- glm(T2 ~ benchmarkDiff + Layoffs, family = gaussian(link = "identity"), data = df2)
summary(model2)

```

Feel free to share your own experiences and encounters with the phenomena of regression to the mean in your people analytics practice.

<!-- RELATED:BEGIN -->
## Related notes
- [[tenure-vs-satisfaction|Simulating the "survivorship" effect in employee satisfaction data over time]]
- [[cross-lagged-panel-modeling|Getting (more) causal insights from employee survey data (without an RCT)]]
- [[glassdoor|When flawed statistical & causal reasoning leads to a valid conclusion anyway]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
- [[multilevel-modeling|Multilevel modeling in people analytics]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-05-10-regression-to-the-mean/) on my blog.
