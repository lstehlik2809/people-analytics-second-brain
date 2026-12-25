---
title: Modeling impact of the COVID-19 pandemic on people’s interest in work-life balance and well-being
description: Illustration of Bayesian segmented regression analysis of interrupted time series data with a testing hypothesis about the impact of the COVID-19 pandemic on increase in people's search interest in work-life balance and well-being.
date: '2020-12-31'
tags:
- well-being
- time-series
- quasi-experiments
- bayesian-statistics
- causal-inference
- r
original: https://blog-about-people-analytics.netlify.app/posts/2020-12-31-segmentedregression/
---

The turn of the year, which is full of all sorts of resolutions to change for the better in our private lives and in our organizations, is a good time to remind ourselves that analytic tools can be very helpful in our efforts to make these resolutions come true. One way they can help us is by verifying that we have really achieved our stated goals and that we are not just fooling ourselves into believing so. We need to keep in mind [Richard Feynman](https://en.wikipedia.org/wiki/Richard_Feynman)'s famous principle of critical thinking...

![](./segmentedregression/feynman.jpg)  


<br>  

One of the tools that can help us with that is [segmented regression analysis of interrupted time series data](https://www.researchgate.net/publication/227681545_Segmented_Regression_Analysis_of_Interrupted_Time_Series_Studies_in_Medication_Use_Research) (thanks to [Masatake Hirono](https://www.linkedin.com/posts/masatakehirono1351_day044-100daysofcode-r-activity-6749580595254456320-qHK_) for pointing me to its existence). It allows us to model changes in various processes and outcomes that follow interventions, while controlling for other types of changes (e.g. trends and seasonality) that may have occurred regardless of the interventions. It is thus very useful for data analysis conducted within studies with a [quasi experimental study design](https://en.wikipedia.org/wiki/Quasi-experiment) that are often in the organizational context the best alternative to the “gold standard” of [randomized controlled trials](https://en.wikipedia.org/wiki/Randomized_controlled_trial) (RCTs) that are not always realizable or politically acceptable.  

## Search interest in work-life balance and well-being  

For illustration, let's use this tool for testing hypothesis about people’s increased interest in topics related to work-life balance and well-being due to the COVID-19 pandemic and subsequent changes in the way people work. As a proxy measure of this interest we will use worldwide search interest data over the last 10 years from [Google Trends](https://trends.google.com/trends/?geo=US) using search terms *work-life balance* and *well-being* (see Fig. 1 and 2 below).

![](./segmentedregression/workLifeBalanceGoogleTrends.png)
*Fig. 1: Interest in “work-life balance” topic over the last 10 years measured as a search interest by Google Trends. The numbers represent search interest relative to the highest point on the chart for the given region and time. A value of 100 is the peak popularity for the term. A value of 50 means that the term is half as popular. A score of 0 means that there was not enough data for this term.*  


<br>  

![](./segmentedregression/wellBeingGoogleTrends.png)
*Fig. 2: Interest in “well-being” topic over the last 10 years measured as a search interest by Google Trends. The numbers represent search interest relative to the highest point on the chart for the given region and time. A value of 100 is the peak popularity for the term. A value of 50 means that the term is half as popular. A score of 0 means that there was not enough data for this term.*  


<br>  

Based solely on the visual inspection of the graphs, it is pretty difficult to tell whether there was some effect of the COVID-19 pandemic or not, especially in the case of work-life balance (for the purpose of this analysis, the beginning of the pandemic is assumed to have started in March 2020). For sure it’s not a job for “inter-ocular trauma test” when the existence of the effect hits you directly between the eyes. We need to rely here on inferential statistics and its ability to help us with distinguishing signal from noise.

Before conducting the analysis itself, we need to wrangle the data from Google Trends a little bit using the recipe presented in [the Wagner et. al (2002) paper](https://www.researchgate.net/publication/227681545_Segmented_Regression_Analysis_of_Interrupted_Time_Series_Studies_in_Medication_Use_Research). Specifically, we need the following five variables (or six, given that we have two dependent variables):  

* **search interest** – a numerical variable representing search interest relative to the highest point on the chart for the given region and time; this variable is truncated within the interval between values of 0 and 100; a value of 100 is the peak popularity for the term; a value of 50 means that the term is half as popular; a score of 0 means that there was not enough data for this term; this variable serves as a dependent (criterion) variable;  
* **elapsed time** – a numerical variable representing the number of months that elapsed from the beginning of the time series; this variable enables estimation of the size and direction of the overall trend in the data;  
* **pandemic** – a binary variable indicating the presence/absence of pandemic; as already mentioned above, for the purpose of this analysis, the beginning of the pandemic is assumed to have started in March 2020; this variable enables estimation of the level change in the interest in work-life balance and well-being immediately after the pandemic outbreak;  
* **elapsed time after pandemic outbreak** – a numerical variable representing the number of months that elapsed from the beginning of pandemic; this variable enables estimation of the change in the trend in the interest in work-life balance and well-being after the outbreak of pandemic;
* **month** – a categorical variable representing specific month within a year; this variable enables controlling for the effect of seasonality.

```r
# uploading library for data manipulation
library(tidyverse)

# uploading data
dfWorkLifeBalance <- readr::read_csv("./workLifeBalanceGoogleTrendData.csv")
dfWellBeing <- readr::read_csv("./wellBeingGoogleTrendData.csv")

dfAll <- dfWorkLifeBalance %>%
  # joining both datasets
  dplyr::left_join(
    dfWellBeing, by = "Month"
    ) %>%
  # changing the format and name of Month variable
  dplyr::mutate(
    Month = stringr::str_glue("{Month}-01"),
    Month = lubridate::ymd(Month)
    ) %>%
  dplyr::rename(
    date = Month
    ) %>%
  # creating new variable month
  dplyr::mutate(
    month = lubridate::month(date, locale = "C", label = TRUE, abbr = TRUE),
    month = factor(month,
                   levels = c("Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"),
                   labels = c("Jan","Feb","Mar","Apr","May", "Jun","Jul","Aug","Sep","Oct","Nov","Dec"),
                   ordered = FALSE)
    ) %>%
  # arranging data in ascending order by date
  dplyr::arrange(
    date
    ) %>%
  # creating new variables
  dplyr::mutate(
    elapsedTime = row_number(),
    pandemic = case_when(
      date >= "2020-03-01" ~ 1,
      TRUE ~ 0
      ),
    elapsedTimeAfterPandemic = cumsum(pandemic)
  ) %>%
  dplyr::mutate(
    pandemic = as.factor(case_when(
        pandemic == 1 ~ "After the pandemic outbreak",
        TRUE ~ "Before the pandemic outbreak"
        ))
  ) %>%
  # changing order of variables in df
  dplyr::select(
    date, workLifeBalance, wellBeing, elapsedTime, month, pandemic, elapsedTimeAfterPandemic
    )
```  
  
  
<br>

Here is a table with the resulting data we will use for testing our hypothesis.  

```r
# uploading library for making user-friendly data table
library(DT)

DT::datatable(
  dfAll,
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

<div class="data-table-preview"><p>Showing 20 of 132 rows and all 7 columns. <a href="https://blog-about-people-analytics.netlify.app/posts/2020-12-31-segmentedregression/">View the full interactive table in the original post</a>.</p><div style="overflow-x:auto;max-width:100%"><table><thead><tr><th>date</th><th>workLifeBalance</th><th>wellBeing</th><th>elapsedTime</th><th>month</th><th>pandemic</th><th>elapsedTimeAfterPandemic</th></tr></thead><tbody><tr><td>2010-01-01</td><td>40</td><td>40</td><td>1</td><td>Jan</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-02-01</td><td>72</td><td>45</td><td>2</td><td>Feb</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-03-01</td><td>48</td><td>49</td><td>3</td><td>Mar</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-04-01</td><td>50</td><td>44</td><td>4</td><td>Apr</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-05-01</td><td>100</td><td>44</td><td>5</td><td>May</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-06-01</td><td>85</td><td>40</td><td>6</td><td>Jun</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-07-01</td><td>68</td><td>29</td><td>7</td><td>Jul</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-08-01</td><td>67</td><td>34</td><td>8</td><td>Aug</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-09-01</td><td>49</td><td>36</td><td>9</td><td>Sep</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-10-01</td><td>56</td><td>39</td><td>10</td><td>Oct</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-11-01</td><td>69</td><td>45</td><td>11</td><td>Nov</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2010-12-01</td><td>55</td><td>35</td><td>12</td><td>Dec</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2011-01-01</td><td>55</td><td>37</td><td>13</td><td>Jan</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2011-02-01</td><td>35</td><td>35</td><td>14</td><td>Feb</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2011-03-01</td><td>60</td><td>50</td><td>15</td><td>Mar</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2011-04-01</td><td>85</td><td>48</td><td>16</td><td>Apr</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2011-05-01</td><td>68</td><td>46</td><td>17</td><td>May</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2011-06-01</td><td>61</td><td>29</td><td>18</td><td>Jun</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2011-07-01</td><td>49</td><td>35</td><td>19</td><td>Jul</td><td>Before the pandemic outbreak</td><td>0</td></tr><tr><td>2011-08-01</td><td>47</td><td>22</td><td>20</td><td>Aug</td><td>Before the pandemic outbreak</td><td>0</td></tr></tbody></table></div></div>
  
*Table 1: Final dataset used for testing hypothesis about impact of the COVID-19 pandemic on people's interest in work-life balance and well-being.*  


<br>  

## Bayesian segmented regression  

We will model our data using common segmented regression models that have following general structure:  

$$Y_{t} = β_{0} + β_{1}*time_{t} + β_{2}*intervention_{t} + β_{3}*time after intervention_{t} + e_{t}$$

The *β<sub>0</sub>* coefficient estimates the baseline level of the outcome variable at time zero; *β<sub>1</sub>* coefficient estimates the change in the mean of the outcome variable that occurs with each unit of time before the intervention (i.e. the baseline trend); *β<sub>2</sub>* coefficient estimates the level change in the mean of the outcome variable immediately after the intervention (i.e. from the end of the preceding segment); and *β<sub>3</sub>* estimates the change in the trend in the mean of the outcome variable per unit of time after the intervention, compared with the trend before the intervention (thus, the sum of *β<sub>1</sub>* and *β<sub>3</sub>* equals to the post-intervention slope). For a better understanding of the model, take a look at the illustrative chart below.

![](./segmentedregression/interruptedTimeSeriesAnalysis.png)

Since we are dealing with correlated and truncated data, we should also include two additional terms in our model, an autocorrelation term and a truncation term, to handle these specific properties of our data.

Now let’s fit the models to the data and check what they tell us about the effect of pandemic on people’s search interest in work-life balance and well-being. We will use [brms r package](https://cran.r-project.org/web/packages/brms/vignettes/brms_overview.pdf) that enables making inferences about statistical models’ parameters within Bayesian inferential framework.  Because of that, we also need to specify some additional parameters (e.g. `chains`, `iter` or `warmup`) of [the Markov Chain Monte Carlo (MCMC) algorithm](https://en.wikipedia.org/wiki/Markov_chain_Monte_Carlo) that will generate posterior samples of our models’ parameters.  

Bayesian framework also enables us to specify priors for estimated parameter and through them include our domain knowledge in the analysis. The specified priors are important for both parameter estimation and hypothesis testing as they define our starting information state before we take into account our data. Here we will use rather wide, uninformative, and only mildly regularizing priors (it means that the results of the inference will be very close to the results of standard, frequentist parameter estimation/hypothesis testing).

```r
# uploading library for Bayesian statistical inference
library(brms)

# checking available priors for the models 
brms::get_prior(
  workLifeBalance | trunc(lb = 0, ub = 100) ~ elapsedTime + pandemic + elapsedTimeAfterPandemic + month + ar(p = 1),
  data = dfAll,
  family = gaussian())

brms::get_prior(
  wellBeing | trunc(lb = 0, ub = 100) ~ elapsedTime + pandemic + elapsedTimeAfterPandemic + month + ar(p = 1),
  data = dfAll,
  family = gaussian())

```

```r
# Fitted with brms 2.23.0 and the cmdstanr backend (CmdStan 2.39.0).
# To reproduce that setup, run options(brms.backend = "cmdstanr") first.
# uploading library for Bayesian statistical inference
library(brms)

# specifying wide, uninformative, and only mildly regularizing priors for predictors in both models
priors <- c(set_prior("normal(0,50)", class = "b", coef = "elapsedTime"),
            set_prior("normal(0,50)", class = "b", coef = "elapsedTimeAfterPandemic"),
            set_prior("normal(0,50)", class = "b", coef = "pandemicBeforethepandemicoutbreak"),
            set_prior("normal(0,50)", class = "b", coef = "monthApr"),
            set_prior("normal(0,50)", class = "b", coef = "monthAug"),
            set_prior("normal(0,50)", class = "b", coef = "monthDec"),
            set_prior("normal(0,50)", class = "b", coef = "monthFeb"),
            set_prior("normal(0,50)", class = "b", coef = "monthJul"),
            set_prior("normal(0,50)", class = "b", coef = "monthJun"),
            set_prior("normal(0,50)", class = "b", coef = "monthMar"),
            set_prior("normal(0,50)", class = "b", coef = "monthMay"),
            set_prior("normal(0,50)", class = "b", coef = "monthNov"),
            set_prior("normal(0,50)", class = "b", coef = "monthOct"),
            set_prior("normal(0,50)", class = "b", coef = "monthSep"))

# defining the statistical model for work-life balance
modelWorkLifeBalance <- brms::brm(
  workLifeBalance | trunc(lb = 0, ub = 100) ~ elapsedTime + pandemic + elapsedTimeAfterPandemic + month + ar(p = 1),
  data = dfAll,
  family = gaussian(),
  prior = priors,
  chains = 4,
  iter = 3000,
  warmup = 1000,
  seed = 12345,
  sample_prior = TRUE
  )

# defining the statistical model for well-being
modelWellBeing <- brms::brm(
  wellBeing | trunc(lb = 0, ub = 100) ~ elapsedTime + pandemic + elapsedTimeAfterPandemic + month + ar(p = 1),
  data = dfAll,
  family = gaussian(),
  prior = priors,
  chains = 4,
  iter = 3000,
  warmup = 1000,
  seed = 678910,
  sample_prior = TRUE
  )
```  
  
  
<br>

## Some necessary sanity checks

Before making any inferences, we should make some sanity checks to be sure that the mechanics of the MCMC algorithm worked well and that we can use generated posterior samples for making inferences about our models’ parameters. There are many ways for doing that, but here we will use only visual check of the MCMC chains. We want plots of these chains look like hairy caterpillar which would indicate convergence of the underlying Markov chain to stationarity and convergence of Monte Carlo estimators to population quantities, respectively. As can be seen in Graph 1 and 2 below, in case of both models we can observe wanted characteristics of the MCMC chains described above. (For additional MCMC diagnostics procedures, see for example [Bayesian Notes](https://jrnold.github.io/bayesian_notes/mcmc-diagnostics.html) from Jeffrey B. Arnold.)     

```r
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

# Inspect the four post-warmup chains for each fitted parameter.
trace_plot <- function(fit, topic) {
  pars <- c("b_Intercept", "b_elapsedTime", "b_pandemicBeforethepandemicoutbreak",
            "b_elapsedTimeAfterPandemic", "ar[1]", "sigma", paste0("b_month", month.abb[-1]))
  labels <- c("Intercept", "Time", "Level contrast", "Slope change",
              "AR(1)", "Residual SD", month.abb[-1])
  chains <- posterior::as_draws_df(fit) %>%
    as_tibble() %>%
    select(.chain, .iteration, all_of(pars)) %>%
    pivot_longer(all_of(pars), names_to = "term") %>%
    mutate(term = factor(term, levels = pars, labels = labels))

  ggplot(chains, aes(.iteration, value, colour = factor(.chain))) +
    geom_line(linewidth = 0.18, alpha = 0.45) +
    facet_wrap(~ term, ncol = 3, scales = "free_y") +
    scale_colour_manual(values = c(teal, "#AD481C", "#65468D", "#3676AE")) +
    scale_x_continuous(breaks = c(1, 1000, 2000)) +
    scale_y_continuous(breaks = scales::breaks_pretty(n = 3)) +
    guides(colour = guide_legend(override.aes = list(linewidth = 1.4, alpha = 1))) +
    labs(title = paste("MCMC chains for", topic), colour = "Chain",
         x = "Iteration after warmup", y = NULL) +
    style +
    theme(legend.position = "top", legend.justification = "left",
          axis.text = element_text(size = 10), panel.grid.major.x = element_blank())
}

trace_plot(modelWorkLifeBalance, "work-life balance")
```

![Traces for all four chains of the work-life balance model overlap across 2,000 post-warmup iterations.](./segmentedregression/unnamed-chunk-5-1.png)
*Graph 1: Trace plots of Markov chains for individual parameters of the modelWorkLifeBalance.*  

<br>

```r
trace_plot(modelWellBeing, "well-being")
```

![Four overlapping chains for the well-being model show no sustained separation over 2,000 post-warmup iterations.](./segmentedregression/unnamed-chunk-6-1.png)
*Graph 2: Trace plots of Markov chains for individual parameters of the modelWellBeing.*

<br>

It is also important to check how well the models fit the data. We can use for this purpose posterior predictive checks that use specified number of sampled posterior values of models' parameters and show how well the fitted models predict observed data. We can see in Graphs 3 and 4 that both models fit the observed data reasonably well.   

```r
# Compare the observed search data with 1,000 replicated series.
check_fit <- function(fit, topic) {
  set.seed(12345)
  sims <- posterior_predict(fit, ndraws = 1000)
  observed <- fit$data[[all.vars(formula(fit)$formula)[1]]]
  bw <- bw.nrd0(observed)
  curve_at <- function(x) density(x, bw = bw, from = 0, to = 100, n = 512)$y
  curves <- apply(sims, 1, curve_at)
  limits <- apply(curves, 1, quantile, probs = c(0.05, 0.5, 0.95))
  data <- tibble(index = seq(0, 100, length.out = 512),
                 observed = curve_at(observed), low = limits[1, ],
                 middle = limits[2, ], high = limits[3, ])

  ggplot(data, aes(index)) +
    geom_ribbon(aes(ymin = low, ymax = high), fill = "#C7DFEA") +
    geom_line(aes(y = middle, colour = "Simulated median"), linewidth = 0.9,
              linetype = "dashed") +
    geom_line(aes(y = observed, colour = "Observed"), linewidth = 1.2) +
    scale_colour_manual(values = c("Observed" = teal, "Simulated median" = "#3D5672")) +
    scale_x_continuous(breaks = seq(0, 100, 20)) +
    labs(title = paste("Model check for", topic),
         subtitle = "Shading covers the middle 90% of 1,000 simulated densities at each point.",
         colour = NULL, x = "Google Trends index", y = "Density") +
    style +
    theme(legend.position = "top", legend.justification = "left",
          legend.margin = margin(0, 0, 6, 0), panel.grid.major.x = element_blank())
}

check_fit(modelWorkLifeBalance, "work-life balance")
```

![Distribution of observed work-life balance search interest compared with 1,000 simulated series and their pointwise 90% ranges.](./segmentedregression/unnamed-chunk-7-1.png)
*Graph 3: Posterior predictive checks comparing simulated/replicated data under the fitted modelWorkLifeBalance with the observed data.*

<br>


```r
check_fit(modelWellBeing, "well-being")
```

![Distribution of observed well-being search interest compared with 1,000 simulated series and their pointwise 90% ranges.](./segmentedregression/unnamed-chunk-8-1.png)
*Graph 4: Posterior predictive checks comparing simulated/replicated data under the fitted modelWellBeing with the observed data.*

<br>

## Results of the analysis

Now, after having sufficient confidence that - using terminology from the [Richard McElreath's book Statistical Rethinking](https://xcelab.net/rm/statistical-rethinking/) - our "small worlds" can pretty accurately mimic the data coming from our real,"big world", we can use our models' parameters to learn something about our research questions. Our primary interest is in the coefficient value of the `pandemicBeforethepandemicoutbreak` and `elapsedTimeAfterPandemic` terms in our models. It expresses how much and in what direction people's search interest in work-life balance and well-being changed immediately after the outbreak of pandemic, and how slope of the trend changed after the pandemic, respectively.  

In Graph 5 and 6 we can see posterior distribution of the `pandemicBeforethepandemicoutbreak` parameter in our two models. In both cases the posterior distribution of the pandemic term is (predominantly or completely) on the left side of the zero value, which supports the claim about existence of the effect of pandemic on people's increased search interest in work-life balance and well-being immediately after the outbreak of pandemic. As is apparent from the graphs, for well-being (Graph 6) this evidence is much stronger than for work-life balance (Graph 5), which corresponds to impression we might have when looking at the original Google Trends charts shown in Fig. 1 and 2.

```r
# The level coefficient is coded as before minus after.
# The slope coefficient is the change in trend after the outbreak.
posterior_plot <- function(fit, topic, slope = FALSE) {
  term <- if (slope) "b_elapsedTimeAfterPandemic" else "b_pandemicBeforethepandemicoutbreak"
  draws <- as.data.frame(fit)[[term]]
  limits <- quantile(draws, c(0.025, 0.975))
  center <- mean(draws)
  window <- if (slope) c(-7, 7) else c(-55, 30)
  curve <- density(draws, n = 1024, from = window[1], to = window[2])
  df <- tibble(value = curve$x, density = curve$y)
  title <- if (slope) "Slope change" else "Level contrast"
  axis <- if (slope) "Change in Google Trends points per month" else
    "Google Trends points before minus after the outbreak"
  note <- if (slope) "Positive values indicate a higher monthly slope after the outbreak." else
    "Negative values indicate higher search interest after the outbreak."
  stats <- sprintf("Mean %.2f     95%% credible interval from %.2f to %.2f",
                   center, limits[1], limits[2])

  ggplot(df, aes(value, density)) +
    geom_area(fill = "#DCE6EB") +
    geom_area(data = filter(df, between(value, limits[1], limits[2])), fill = "#81B3C5") +
    geom_line(colour = "#155D73", linewidth = 0.8) +
    geom_vline(xintercept = 0, linetype = "dashed", colour = ink, linewidth = 0.7) +
    geom_vline(xintercept = center, colour = "#155D73", linewidth = 0.9) +
    scale_x_continuous(breaks = if (slope) seq(-6, 6, 2) else seq(-50, 30, 10),
                       expand = c(0, 0)) +
    scale_y_continuous(breaks = NULL, expand = expansion(mult = c(0, 0.04))) +
    labs(title = paste(title, "for", topic), subtitle = stats,
         x = axis, y = NULL, caption = note) +
    style +
    theme(plot.subtitle = element_text(colour = "#155D73", face = "bold"),
          panel.grid.major = element_blank())
}

posterior_plot(modelWorkLifeBalance, "work-life balance")
```

![The work-life balance level contrast is about minus 14 index points. Its 95% credible interval crosses zero.](./segmentedregression/unnamed-chunk-9-1.png)
*Graph 5: Visualization of the posterior distribution of the `pandemicBeforethepandemicoutbreak` parameter in the modelWorkLifeBalance.*  


<br>  

```r
posterior_plot(modelWellBeing, "well-being")
```

![The well-being level contrast is about minus 21 points. Its 95% credible interval lies entirely below zero.](./segmentedregression/unnamed-chunk-10-1.png)
*Graph 6: Visualization of the posterior distribution of the `pandemicBeforethepandemicoutbreak` parameter in the modelWellBeing.*  


<br>  

To generate more summary statistics about posterior distributions (and also some diagnostic information like `Rhat` or `ESS`), we can use `summary()` function.

```r
# generating a summary of the results for modelWorkLifeBalance 
summary(modelWorkLifeBalance)

```  


<br>  

```r
# generating a summary of the results for modelWellBeing 
summary(modelWellBeing)

```  


<br>

Given that for work-life balance model the posterior distribution of pandemic term crosses the zero value, it would be useful to know how strong is the evidence in the favor of hypothesis that pandemic term is lower than zero. For that purpose we can extract posterior samples and use them for calculation of the proportion of values that are larger/smaller than zero. The resulting proportions show that the vast majority (around 92%) of posterior distribution lies below zero.

```r
# Proportion of posterior draws below zero
samples <- as.data.frame(modelWorkLifeBalance)
mean(samples$b_pandemicBeforethepandemicoutbreak < 0)
```  

<br>

Now let's check the parameter `elapsedTimeAfterPandemic`. Its posterior distribution in both models "safely" includes zero value, which indicates that there is not huge support for positive change in trend after the outbreak of pandemic.   


```r
posterior_plot(modelWorkLifeBalance, "work-life balance", slope = TRUE)
```

![The 95% credible interval for the monthly change in the work-life balance trend includes zero.](./segmentedregression/unnamed-chunk-14-1.png)
*Graph 7: Visualization of the posterior distribution of the `elapsedTimeAfterPandemic` parameter in the modelWorkLifeBalance.*

<br>  

```r
posterior_plot(modelWellBeing, "well-being", slope = TRUE)
```

![The 95% credible interval for the monthly change in the well-being trend includes zero.](./segmentedregression/unnamed-chunk-15-1.png)
*Graph 8: Visualization of the posterior distribution of the `elapsedTimeAfterPandemic` parameter in the modelWellBeing.*

<br>

In conclusion, we can say that there is some evidence that the COVID-19 pandemic has prompted people to be more interested in topics related to work-life balance and well-being. I wish us all to be able to transform our increased interest in these topics into truly increased quality of our personal and professional lives. It would be a shame not to use that extra incentive many of us have now for making significant change in our lives.

<!-- RELATED:BEGIN -->
## Related notes
- [[people-analytics-popularity-after-covid|The impact of the COVID pandemic on the popularity of people analytics]]
- [[nobel-prize-and-causal-inference-popularity|Did the Nobel Prize put causal inference on the public radar?]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
- [[did-with-repeated-cross-sectional-data|What a European cigarette tax study taught me about employee listening]]
- [[cross-lagged-panel-modeling|Getting (more) causal insights from employee survey data (without an RCT)]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2020-12-31-segmentedregression/) on my blog.
