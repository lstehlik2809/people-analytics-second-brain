---
title: What actually makes us happier?
description: A quick rundown of some surprising and not-so-surprising findings from a recent systematic review on how well happiness interventions work.
date: '2025-05-06'
tags:
- well-being
- meta-analysis
- experiments
- r
original: https://blog-about-people-analytics.netlify.app/posts/2025-05-06-systematic-review-of-happiness-interventions/
---

A recent systematic review by [Folk & Dunn (2024)](https://www.annualreviews.org/content/journals/10.1146/annurev-psych-022423-030818) explored what actually boosts our subjective well-being by focusing only on preregistered experiments—studies with pre-declared analysis plans that help prevent cherry-picking and the inflated effect sizes that plagued earlier happiness research.

**What seems to work:** *Being more sociable* - Even brief interactions with strangers boost mood • *Smiling naturally* - The facial feedback effect is real (when not forced) • *Injecting novelty* - Treating regular weekends like vacations improves satisfaction • *Financial support* - Cash transfers to disadvantaged populations create lasting happiness gains

**Mixed or limited evidence:** *Practicing gratitude* - Shows immediate benefits but lacks long-term effects • *Prosocial spending* - Using money to benefit others works, but effects are small • *Reducing social media* - Brief breaks don't help, but month-long breaks might • *Buying time-saving services* - Works for busy professionals but not for financially constrained populations

**What doesn't seem to work (despite popular belief):** *Random acts of kindnes*s - No clear evidence they boost happiness • *Meditation* - Limited evidence for mood benefits • *Volunteering* - Surprisingly, no evidence from rigorous studies • *Changing diet* - Fruit/vegetable consumption showed no significant benefits.

Key Takeaway: Many popular happiness strategies aren't backed by strong evidence. The most reliable path might be simpler: be more social, smile more genuinely, seek novel experiences, and if possible, help provide financial security to those in need. Having said that, we should not expect miracles as effect sizes for happiness interventions are typically small (d ≈ 0.20; see attached charts below with four major outcome variables for illustration).

```r
library(tidyverse)

# Read the local copy or download the article's source data.
data_file <- function(name) {
  if (file.exists(name)) return(name)
  path <- tempfile(fileext = paste0(".", tools::file_ext(name)))
  base <- "https://blog-about-people-analytics.netlify.app/posts/2025-05-06-systematic-review-of-happiness-interventions/"
  download.file(paste0(base, name), path, mode = "wb", quiet = TRUE)
  path
}

data <- readxl::read_xlsx(data_file("results.xlsx"))

outcomes <- c("positive_affect", "negative_affect",
              "life_general_satisfaction", "happiness")
labels <- c("Positive affect", "Negative affect", "Life & general satisfaction", "Happiness")
# Keep source order across all four panels, including rows without estimates.
observations <- data %>%
  mutate(row = match(intervention, rev(unique(intervention)))) %>%
  pivot_longer(all_of(outcomes), names_to = "measure", values_to = "d") %>%
  mutate(outcome = factor(measure, outcomes, labels),
         decrease = measure == "negative_affect")
missing_rows <- observations %>%
  group_by(outcome, row) %>% summarise(empty = all(is.na(d)), .groups = "drop") %>%
  filter(empty)

# Stack nearby dots vertically without changing their effect sizes.
stack_dots <- function(x) {
  lane <- integer(length(x))
  for (j in seq_along(x)) {
    near <- which(abs(x - x[j]) < 0.073 & seq_along(x) < j)
    lane[j] <- min(setdiff(seq_along(x), lane[near]))
  }
  (lane - mean(range(lane))) * 0.174
}
points <- observations %>%
  drop_na(d) %>% arrange(d) %>% group_by(outcome, row) %>%
  mutate(y = row + stack_dots(d)) %>% ungroup()
stopifnot(nrow(points) == 95, max(abs(points$y - points$row)) < 0.45)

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

ggplot(points, aes(d, y)) +
  geom_hline(yintercept = 1:12, colour = "#E8EEF1") +
  geom_vline(xintercept = 0, colour = ink, linewidth = 0.6) +
  geom_point(aes(colour = decrease), size = 1.72) +
  geom_text(data = missing_rows, aes(y = row), x = 1.18, label = "n/a",
            inherit.aes = FALSE, size = 3.8, colour = slate) +
  facet_wrap(~outcome, ncol = 2, axes = "all_x") +
  scale_colour_manual(values = c("FALSE" = petrol, "TRUE" = rust)) +
  scale_x_continuous(breaks = seq(-0.5, 1, 0.5), limits = c(-0.65, 1.35)) +
  scale_y_continuous(breaks = 1:12, labels = str_wrap(rev(unique(data$intervention)), 24),
                     expand = expansion(add = 0.55)) +
  labs(title = "How do interventions affect well-being?",
       subtitle = "Each dot is one study estimate. Zero means no difference.\nLower negative affect is better. For the other outcomes, higher is better.",
       x = "Effect size (Cohen’s d)", y = NULL,
       caption = "n/a means no estimate was available for that outcome.\nSource  Folk & Dunn (2024), review of preregistered experiments.") +
  style +
  theme(panel.spacing = grid::unit(1.2, "lines"),
        axis.text.y = element_text(size = 11.5, lineheight = 0.96),
        strip.text = element_text(size = 12, face = "bold", hjust = 0))

```

![Study estimates for 12 interventions across four outcomes. Lower negative affect and higher values on the other three outcomes are favorable. Missing results are marked n/a.](./systematic-review-of-happiness-interventions/unnamed-chunk-1-1.png)

*Note: I put the charts together myself using data from the paper—so any slip-ups in the visuals are on me.*

⚠️ A few limitations are worth noting: the review included only 65 preregistered studies, many of which relied on WEIRD (Western, Educated, Industrialized, Rich, Democratic) populations and measured only short-term effects, limiting the ability to draw conclusions about long-term happiness. Additionally, some outcomes may have been influenced by participants’ expectations rather than the interventions themselves.

<!-- RELATED:BEGIN -->
## Related notes
- [[happiness-and-income|Happy today, richer tomorrow?]]
- [[engagement-interventions|Effectiveness of interventions for encreasing employee engagement]]
- [[nudge-effectiveness|Signal vs. Noise: Why we can’t yet identify effective nudges]]
- [[personality-and-work-engagement|Putting the "ideal" personality for high work engagement in a broader context]]
- [[micro-breaks|Effectiveness of micro-breaks at work]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2025-05-06-systematic-review-of-happiness-interventions/) on my blog.
