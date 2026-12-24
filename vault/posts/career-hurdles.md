---
title: And what are your career hurdles?
description: Visualization of the results from a meta-analytic review of the hurdles to subjective career success.
date: '2025-02-05'
tags:
- career-development
- i-o-psychology
- meta-analysis
original: https://blog-about-people-analytics.netlify.app/posts/2025-02-05-career-hurdles/
---

I came across an interesting meta-analytic review by [Ng & Feldman (2014)](https://www.sciencedirect.com/science/article/pii/S0001879114000761) that might be useful for setting priors about the hurdles people face when it comes to their perception of subjective career success (SCS). The authors estimated the impact of 54 specific hurdles, grouped into six categories that can potentially lower people's SCS:

1. Trait-related
2. Social-network-related
3. Skill-related
4. Organizational and job-related
5. Motivational
6. Background-related hurdles

On average, the strongest negative effects were found in the social and organizational hurdle groups, followed by trait-related and motivational hurdles. Interestingly, background-related and skill-related hurdles weren’t strongly associated with SCS. I’d say that’s good news, considering how non/malleable some of these types of hurdles can be 🤔

```r
library(tidyverse)
library(readxl)

# Keep the six groups in article order. Within groups, sort by upper CI.
groups <- c("Trait-related hurdles", "Social network hurdles",
            "Skill-related hurdles", "Organizational and job hurdles",
            "Motivational hurdles", "Background-related hurdles")

hurdles <- read_excel("career_hurdles_95CI.xlsx") %>%
  rename(lo = `95% CI Lower`, hi = `95% CI Upper`) %>%
  mutate(Category = factor(Category, levels = groups)) %>%
  arrange(Category, hi) %>%
  mutate(item = fct_rev(fct_inorder(Hurdle)),
         estimate = sprintf("%.2f", rc))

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

# Repeat the same correlation scale so distant groups remain comparable.
ggplot(hurdles, aes(rc, item)) +
  geom_vline(xintercept = 0, colour = slate, linetype = "dashed") +
  geom_segment(aes(x = lo, xend = hi, yend = item), colour = slate,
               linewidth = 0.9, lineend = "round") +
  geom_point(colour = petrol, size = 2.7) +
  geom_text(aes(x = .36, label = estimate), hjust = 1,
            colour = ink, size = 4.1) +
  facet_wrap(~ Category, ncol = 1, scales = "free_y",
             space = "free_y", axes = "all_x") +
  scale_y_discrete(labels = function(x) str_wrap(str_squish(x), 34),
                   expand = expansion(add = .6)) +
  scale_x_continuous(breaks = c(-.9, -.6, -.3, 0), limits = c(-.95, .38),
                     expand = c(0, 0)) +
  labs(title = "Career hurdles and perceived career success",
       subtitle = "Corrected correlations and 95% confidence intervals\nNegative values indicate lower subjective career success.",
       x = NULL, y = NULL,
       caption = paste("Ng & Feldman (2014)  ·  Sample-size weighted estimates.",
                       "Rows are ordered by the upper confidence limit in each group.",
                       "Some intervals are narrower than the dot at the reported precision.",
                       sep = "\n")) +
  style +
  theme(panel.spacing.y = grid::unit(14, "pt"),
        panel.grid.major.y = element_line(colour = "#EDF1F2"),
        strip.background = element_rect(fill = "#E8F0F3", colour = NA),
        strip.text = element_text(colour = petrol, margin = margin(6, 6, 6, 6)),
        axis.text.y = element_text(hjust = 0, size = 12, lineheight = .94))

```

![Corrected correlations with subjective career success for 54 hurdles in six groups, with 95% confidence intervals. Unmet expectations had the strongest negative estimate (-0.77). Most background estimates were close to zero.](./career-hurdles/unnamed-chunk-1-1.png)
P.S. As is evident from the code snippet above, the attached chart isn't straight from the paper. I made it based on the results presented there, so any mistakes in the chart are on me!

<!-- RELATED:BEGIN -->
## Related notes
- [[vocational-interests|Vocational interests don't seem so uninteresting after all]]
- [[selection-procedures-validity-update|Visualizing shifts in validity estimates for selection procedures]]
- [[life-success-personality-profiles|The Big Five and different ways of succeeding]]
- [[how-personality-risks-co-occur|How personality risks co-occur?]]
- [[insights-discovery-and-skills|Do Insights Discovery ‘colors’ relate to self-reported skills?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2025-02-05-career-hurdles/) on my blog.
