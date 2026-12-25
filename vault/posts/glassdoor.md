---
title: When flawed statistical & causal reasoning leads to a valid conclusion anyway
description: Comparison of Glassdoor ratings from current and former employees.
date: '2023-04-24'
tags:
- glassdoor
- engagement-and-satisfaction
- employee-turnover
- multilevel-modeling
- r
original: https://blog-about-people-analytics.netlify.app/posts/2023-04-24-glassdoor/
---

One simple lesson from the observation that former employees tend to rate their employers more harshly on Glassdoor compared to current employees: **Strive to retain your employees, and you'll likely have a more satisfied workforce and better Glassdoor ratings** 😁

```r
# uploading library
library(tidyverse)

# uploading data (link to the original dataset: https://www.kaggle.com/datasets/davidgauthier/glassdoor-job-reviews/code)
# data <- readr::read_csv("./glassdoor_reviews.csv")
#
# # preparing data
# mydata <- data %>%
#   # selecting relevant vars
#   dplyr::select(firm, current, overall_rating, work_life_balance, culture_values, career_opp, comp_benefits, senior_mgmt) %>%
#   # keeping companies with at least 500 records
#   dplyr::group_by(firm) %>%
#   dplyr::mutate(n = n()) %>%
#   dplyr::ungroup() %>%
#   dplyr::filter(n >= 500) %>%
#   dplyr::select(-n) %>%
#   # renaming employee status and keeping only current and former employees
#   dplyr::mutate(
#     status = tolower(current),
#     status = case_when(
#       stringr::str_detect(status, "\\bcurrent\\b") ~ "Current employee",
#       stringr::str_detect(status, "\\bformer\\b") ~ "Former employee",
#       TRUE ~ "Unknown"
#     )
#     ) %>%
#   dplyr::filter(status != "Unknown") %>%
#   dplyr::select(-current) %>%
#   # changing wide format to long one
#   tidyr::pivot_longer(overall_rating:senior_mgmt, names_to = "rating_dimension", values_to = "value") %>%
#   # removing missing values
#   dplyr::filter(!is.na(value)) %>%
#   # renaming rating dimensions
#   dplyr::mutate(rating_dimension = case_when(
#     rating_dimension == "overall_rating" ~ "Overall rating",
#     rating_dimension == "work_life_balance" ~ "Work-life balance",
#     rating_dimension == "culture_values" ~ "Culture values",
#     rating_dimension == "career_opp" ~ "Career opportunities",
#     rating_dimension == "comp_benefits" ~ "Compensation & benefits",
#     rating_dimension == "senior_mgmt" ~ "Senior management",
#     TRUE ~ "Unknown"
#   )
#   ) %>%
#   # removing unknown rating dimensions
#   dplyr::filter(rating_dimension != "Unknown")

# Use the same filtered ratings for the chart and the model below.
path <- "glassdoor_reviews_filtered.RDS"
if (!file.exists(path)) {
  path <- tempfile(fileext = ".RDS")
  download.file(
    "https://blog-about-people-analytics.netlify.app/posts/2023-04-24-glassdoor/glassdoor_reviews_filtered.RDS",
    path, mode = "wb", quiet = TRUE
  )
}
mydata <- readRDS(path)

# Each non-missing rating has equal weight within its dimension and status.
# Pooling counts keeps firms in the denominator even for unobserved scores.
areas <- c("Overall rating", "Work-life balance", "Culture values",
           "Career opportunities", "Compensation & benefits", "Senior management")
scores <- mydata %>%
  count(rating_dimension, status, value) %>%
  group_by(rating_dimension, status) %>%
  complete(value = 1:5, fill = list(n = 0L)) %>%
  mutate(share = n / sum(n)) %>%
  ungroup() %>%
  mutate(rating_dimension = factor(rating_dimension, levels = areas),
         group = recode(status, "Current employee" = "Current", "Former employee" = "Former"))
# Sum the two highest scores within each group. Keep all five in scores.
summary_data <- scores %>%
  filter(value >= 4) %>%
  group_by(rating_dimension, group) %>%
  summarise(high = 100 * sum(share), .groups = "drop") %>%
  pivot_wider(names_from = group, values_from = high) %>%
  mutate(gap = Current - Former, overall = rating_dimension == "Overall rating",
         area = if_else(rating_dimension == "Culture values", "Culture & values",
                        as.character(rating_dimension))) %>%
  arrange(desc(overall), desc(gap)) %>%
  mutate(y = n() - row_number() + 1 + 0.3 * overall)

ink <- "#182F3B"
petrol <- "#155D73"
slate <- "#587187"
percent <- function(x) sprintf("%.1f%%", x)

# The two percentage columns sit to the left of the bars' zero line.
ggplot(summary_data, aes(y = y)) +
  geom_hline(yintercept = c(5.65, 6.85), colour = "#C4D0D6") +
  annotate("text", x = -37.6, y = 7.3, label = "Area", hjust = 0,
           fontface = "bold", colour = ink, size = 5) +
  annotate("text", x = c(-12.5, -4.9), y = 7.3, label = c("Current", "Former"),
           fontface = "bold", colour = ink, size = 5) +
  annotate("text", x = 0, y = 7.3, label = "Gap (percentage points)",
           hjust = 0, fontface = "bold", colour = ink, size = 5) +
  geom_text(aes(label = area), x = -37.6, hjust = 0, colour = ink, size = 5.2) +
  geom_text(aes(label = percent(Current)), x = -12.5, colour = ink, size = 5.2) +
  geom_text(aes(label = percent(Former)), x = -4.9, colour = ink, size = 5.2) +
  geom_col(aes(x = gap, fill = overall), width = 0.48, orientation = "y") +
  scale_fill_manual(values = c("TRUE" = slate, "FALSE" = petrol), guide = "none") +
  geom_text(aes(x = gap + 0.7, label = sprintf("%+.1f", gap)),
            hjust = 0, fontface = "bold", size = 5.2, colour = ink) +
  coord_cartesian(xlim = c(-37.6, 20.6), ylim = c(0.45, 7.65), expand = FALSE) +
  labs(title = "Current employees rated employers higher",
       subtitle = "Share of 4- and 5-star ratings by employee status",
       caption = paste("Gap = current minus former, calculated before rounding.",
                       "Glassdoor  ·  792,390 overall ratings across 165 companies.",
                       "Counts vary by area. No adjustment for differences between firms.", sep = "\n")) +
  theme_void(base_size = 14) +
  theme(plot.title = element_text(size = 18, face = "bold", colour = ink),
        plot.subtitle = element_text(colour = "#395160", margin = margin(t = 5, b = 14)),
        plot.caption = element_text(size = 12.5, colour = "#435969", hjust = 0,
                                    margin = margin(t = 8), lineheight = 1.15),
        plot.margin = margin(8, 8, 8, 8))

```

![Current employees gave 4 or 5 stars in 65.9% of overall ratings, compared with 54.0% for former employees. The gap in percentage points was 13.7 for culture and values, 12.0 for career opportunities, 12.0 for senior management, 10.5 for work-life balance and 5.8 for compensation and benefits.](./glassdoor/unnamed-chunk-1-1.png)

On a more serious note, it may be quite interesting and potentially useful to examine the order of estimated differences in specific areas between current and former employees as it may provide some insights on which areas to focus on when trying to retain employees within the company. We can use a multilevel ordered regression analysis on a random sample of 300 ratings per company for this purpose.  

```r
# uploading libraries
library(ordinal)
library(broom.mixed)
library(parameters)

# modeling responses using multilevel ordered regression analysis
fits <- data.frame()
# looping over individual dimensions
for(scale in c("Overall rating", "Work-life balance", "Culture values", "Career opportunities", "Compensation & benefits", "Senior management")){
  #print(scale)
  set.seed(1234)
  model <- ordinal::clmm("value ~ status + (1 | firm)", data = mydata %>% dplyr::filter(rating_dimension == scale) %>% dplyr::mutate(value = factor(value,ordered = TRUE)) %>% dplyr::group_by(firm) %>% dplyr::sample_n(300) %>% dplyr::ungroup())
  #summary(model)
  
  # extracting information about fitted models
  supp <- broom.mixed::tidy(model) %>%
    dplyr::filter(term == "statusFormer employee") %>%
    dplyr::bind_cols(parameters::ci(model) %>% filter(Parameter == "statusFormer employee") %>% select(CI_low, CI_high)) %>%
    dplyr::select(-coef.type) %>%
    dplyr::mutate(scale = scale) %>%
    dplyr::select(scale, everything())
  
  fits <- dplyr::bind_rows(fits, supp)
  
}

fits %>%
  arrange(estimate)

```

Caveat: As the title of this post implies, readers should be aware that numerous biases can distort the portrayal of employee experiences reflected in Glassdoor ratings. Some of the most significant biases include survivorship bias, social desirability, non-response bias, self-selection, and motivated reasoning.

[Dr. Paul De Young's](https://www.linkedin.com/in/pauldeyoungphd) personal experience in this regard is quite telling: *"There is often a high preponderance of phony ratings among so-called current employees on Glassdoor. Beware of bogus “part time” current employees giving high ratings, especially if the company does not employ a lot of part-time employees.Also, I learned from an HR executive that if you want to get ratings up on Glassdoor, encourage ALL your employees to rate the company. Most often it is the mistreated employees who post because this is an outlet for their misfortune. By getting more employees to rate, chances are your ratings will increase. Watch for actively monitored employers on Glassdoor. You can usually tell a bogus rating because there is a high rating with very few comments in jobs that do not exist. The first thing I do when looking at a company is to filter out the part time employees and look at the impact on the overall scores. If they jump down, you have to wonder about the validity of the ratings. Read the comments, they are more telling. There are all kinds of ways to game the system. Glassdoor is helpful, but doesn’t always give you a valid picture without looking at the details, which is where the devil lives."*

However, it doesn't mean that there is no signal in Glassdoor ratings. For example, [behavioral scientists at Culture Amp](https://www.cultureamp.com/blog/improving-glassdoor-scores-engagement-data) investigated the relationship between Glassdoor ratings and employee engagement data collected by Culture Amp. The findings suggested a strong correlation between employee engagement and Glassdoor ratings, particularly as the number of reviews increases (r = 0.69 for 100+ reviews). Companies with higher engagement scores tended to have better Glassdoor ratings, including higher CEO approval percentages and a greater likelihood of being recommended as a workplace. The study also identified the five factors with the largest relationship to Glassdoor scores, which included Learning and Development, Service and Quality Focus, Decision-making, Leadership, and Collaboration.

<!-- RELATED:BEGIN -->
## Related notes
- [[honesty-in-engagement-vs-exit-surveys|Are people during exit surveys more honest in their responses than in engagement surveys?]]
- [[company-culture-and-financial-performance|Company culture as a forward signal of financial performance?]]
- [[you-said-we-did|‘You Said, We Did’ matters - maybe just not as distinctly as we assume]]
- [[probability-of-comments-in-a-survey|What makes people more likely to comment on a question in an employee survey?]]
- [[predictors-of-stay-intentions-vs-actual-resignations|Talk vs. Walk: Predictors of staying intentions vs. actual quitting behavior]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-04-24-glassdoor/) on my blog.
