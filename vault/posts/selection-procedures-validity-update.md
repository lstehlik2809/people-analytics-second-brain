---
title: Visualizing shifts in validity estimates for selection procedures
description: Let's take a slopegraph perspective to assess changes in estimates of the validity of selection procedures.
date: '2023-05-26'
tags:
- i-o-psychology
- validity
- employee-selection
- meta-analysis
- data-visualization
original: https://blog-about-people-analytics.netlify.app/posts/2023-05-26-selection-procedures-validity-update/
---

I suppose that many, if not the majority, of I/O psychology and people analytics folks have already heard about a new meta-analytic estimation of validity for selection procedures that is based on a more realistic range-restriction correction performed by [Sackett et al. (2022)](https://psycnet.apa.org/record/2022-17327-001).   

Numerous articles have explored the results of this meta-analysis and its presumed implications for the hiring process. However, what I found lacking was a clear visual representation of the changes in the validity estimates, including the original article.

Because I needed one for a training I was conducting on people analytics and EB-HRM, I created one. Given the nature of the change to be shown, I chose a slopegraph that nicely and intuitively illustrates a two-point change.

```r
library(tidyverse)
library(readxl)

# A slope requires an estimate in both studies.
paired <- read_excel("data.xlsx") %>%
  drop_na(Hunter, Sackett) %>%
  mutate(
    method = str_replace(SelectionProcedure, "Employment interviews – (.*)",
                         "\\1 interviews") %>% str_to_sentence(),
    method = recode(method, "Conscientiousness- overall" = "Conscientiousness",
                    "Empirically keyed biodata" = "Keyed biodata"),
    change = Sackett - Hunter,
    focus = case_when(change == min(change) ~ "drop",
                      change == max(change) ~ "rise", TRUE ~ "other")
  ) %>%
  arrange(focus != "other")

# Space the labels only. The line endpoints retain the exact estimates.
ends <- paired %>%
  pivot_longer(c(Hunter, Sackett), names_to = "study", values_to = "score") %>%
  group_by(study) %>%
  arrange(desc(score), desc(change), .by_group = TRUE) %>%
  mutate(
    left = study == "Hunter",
    x = if_else(left, 0, 1),
    label_y = if (first(left)) {
      c(.568, .53, .492, .454, .416, .378, .34, .302, .264, .18, .10)
    } else {
      c(.49, .452, .414, .376, .338, .30, .262, .224, .186, .148, .07)
    },
    label = if_else(left, sprintf("%s   %.2f", method, score),
                    sprintf("%.2f   %s", score, method))
  ) %>% ungroup()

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

ggplot(paired, aes(colour = focus)) +
  geom_segment(aes(x = 0, xend = 1, y = Hunter, yend = Sackett,
                   linewidth = focus)) +
  geom_segment(data = ends, aes(x = x, y = score, yend = label_y,
               xend = if_else(left, -0.13, 1.13)), linewidth = 0.4) +
  geom_point(data = ends, aes(x, score), size = 2.7) +
  geom_text(data = ends, aes(x = if_else(left, -0.16, 1.16),
            y = label_y, label = label, hjust = as.numeric(left),
            fontface = if_else(focus == "other", "plain", "bold")), size = 3.9) +
  annotate("text", x = c(0, 1), y = .625,
           label = c("Schmidt & Hunter (1998)", "Sackett et al. (2022)"),
           hjust = c(0.9, 0.1), colour = ink, fontface = "bold", size = 4.5) +
  scale_colour_manual(values = c(other = "#496173", drop = "#AE4419", rise = teal)) +
  scale_linewidth_manual(values = c(other = 0.55, drop = 1.4, rise = 1.4)) +
  coord_cartesian(xlim = c(-1.32, 2.32), ylim = c(.05, .65), expand = FALSE) +
  labs(title = "Validity estimates fell for 9 of 11 selection methods",
       subtitle = "Work samples saw the largest drop. Interests saw the largest increase.",
       caption = "11 of 33 methods appear in both meta-analyses. Tied estimates share a dot.") +
  style +
  theme(legend.position = "none", panel.grid.major = element_blank(),
        axis.text = element_blank(), axis.title.x = element_blank(), axis.title.y = element_blank())

```

![Nine of 11 shared methods had lower validity estimates in 2022 than in 1998. Work sample tests fell from 0.54 to 0.33, while interests rose from 0.10 to 0.24.](./selection-procedures-validity-update/unnamed-chunk-1-1.png)

Maybe the visualization will come in handy for you as well when trying to "rewire" your long-held beliefs and assumptions. It should make clearer in what direction and to what extent to do so 😉

<!-- RELATED:BEGIN -->
## Related notes
- [[vocational-interests|Vocational interests don't seem so uninteresting after all]]
- [[regression-to-the-mean|Employee commitment over time & regression to the mean]]
- [[gender-gap-in-hiring-decisions|Evidence on the presence of gender bias in selection settings]]
- [[career-hurdles|And what are your career hurdles?]]
- [[insights-discovery-and-skills|Do Insights Discovery ‘colors’ relate to self-reported skills?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-05-26-selection-procedures-validity-update/) on my blog.
