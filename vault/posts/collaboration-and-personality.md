---
title: Collaboration and personality
description: Personality is not fate, at least when it comes to the level of engagement in corporate communication and collaboration.
date: '2022-09-17'
tags:
- collaboration
- communication
- personality
- big-five
- r
original: https://blog-about-people-analytics.netlify.app/posts/2022-09-17-collaboration-and-personality/
---

One of [our](https://www.timeisltd.com/) clients once asked us to what extent employees’ level of engagement in corporate communication and collaboration is driven by their personality and to what extent by their job role, the conditions in which they work, and other factors outside their personality.

Our first answer was that the latter probably plays a more significant role than the former, but it was difficult to answer more specifically because we did not yet have all the data we needed to quantify the tightness of this relationship. This motivated me to look at existing research on this topic to help us better set our apriori expectations on this issue.

With the help of [metaBus](http://metabus.org/), an amazing platform for curating, searching, and summarizing research findings from the social and organizational sciences, I was able to get the results of over 100 studies on the relationship between employees’ [Big 5 personality traits](https://en.wikipedia.org/wiki/Big_Five_personality_traits) and the amount of interaction and networking behavior they engage in. Among the criteria for the amount of interaction were variables like contact frequency, frequency of participation, communication frequency, meeting frequency, hours of interaction, interaction duration, etc. For networking behavior there were criteria as liaison, building networks, relationship building, network activity, maintaining contacts, increasing internal visibility, network ability, and informal network.

```r
# The following concepts were used to search for relevant studies on the metaBus platform (their respective codes are given in brackets):
# Big 5 (20443)
# Amount of interaction (20287)
# Networking behavior (80017)

# uploading libraries
library(tidyverse) # for data manipulation and visualization
library(ggridges) # for data visualization
# Read the local copy or download the article's source data.
data_file <- function(name) {
  if (file.exists(name)) return(name)
  path <- tempfile(fileext = paste0(".", tools::file_ext(name)))
  base <- "https://blog-about-people-analytics.netlify.app/posts/2022-09-17-collaboration-and-personality/"
  download.file(paste0(base, name), path, mode = "wb", quiet = TRUE)
  path
}


# data preparation
# uploading data
interaction <- readr::read_csv(data_file("interactionAmount.csv"), show_col_types = FALSE)
networking <- readr::read_csv(data_file("networkingBehavior.csv"), show_col_types = FALSE)

# preparing dataset for amount of interaction concept
interactionPrep <- interaction %>%
  dplyr::filter(
    # removing non-relevant personality characteristics
    !Var1 %in% c("Empathic concern"),
    # limiting to studies conducted at the individual level
    Var2Unit == "Individual"
  ) %>%
  # reversing Neuroticism to Emotional Stability
  dplyr::mutate(
    r = case_when(
      Var1 == "Neuroticism" ~ r*-1,
      TRUE ~ r
    )
  ) %>%
  # uniting the names of personality characteristics across the studies
  dplyr::mutate(
    Var1 = case_when(
      stringr::str_detect(Var1, "Extraversion") | stringr::str_detect(Var1, "Extroversion") | stringr::str_detect(Var1, "extraversion") ~ "Extraversion",
      stringr::str_detect(Var1, "Openness to experience") | stringr::str_detect(Var1, "openness") ~ "Openness",
      stringr::str_detect(Var1, "agreeableness") ~ "Agreeableness",
      stringr::str_detect(Var1, "emotional stability") | stringr::str_detect(Var1, "Neuroticism") ~ "Emotional Stability",
      stringr::str_detect(Var1, "Conscientious") | stringr::str_detect(Var1, "Consciousness") ~ "Conscientiousness",
      TRUE ~ Var1
    )
  )

# preparing dataset for networking behavior concept
networkingPrep <- networking %>%
  dplyr::filter(
    Var2Unit == "Individual"
  ) %>%
  # reversing Neuroticism to Emotional Stability
  dplyr::mutate(
    r = case_when(
      Var1 == "Neuroticism" ~ r*-1,
      TRUE ~ r
    )
  ) %>%
  # uniting the names of personality characteristics across the studies
  dplyr::mutate(
    Var1 = case_when(
      stringr::str_detect(Var1, "Openness") ~ "Openness",
      stringr::str_detect(Var1, "Emotional stability") | stringr::str_detect(Var1, "Neuroticism") ~ "Emotional Stability",
      stringr::str_detect(Var1, "Conscientious") | stringr::str_detect(Var1, "Consciousness") ~ "Conscientiousness",
      TRUE ~ Var1
    )
  )

# Count individual estimates after filtering, with no study weights.
effects <- bind_rows(Interaction = interactionPrep, Networking = networkingPrep,
                     .id = "measure") %>%
  mutate(trait = factor(Var1, rev(c("Extraversion", "Openness", "Agreeableness",
                                   "Conscientiousness", "Emotional Stability"))),
         y = as.numeric(trait))
stopifnot(!anyNA(effects$trait), all(between(effects$r, -0.5, 0.6)))
stats <- effects %>%
  group_by(measure, y) %>%
  summarise(low = quantile(r, 0.25), mid = median(r), high = quantile(r, 0.75),
            count = n(), .groups = "drop")
headers <- c(Interaction = sprintf("Interaction  (n = %d)", nrow(interactionPrep)),
             Networking = sprintf("Networking  (n = %d)", nrow(networkingPrep)))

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

ggplot(effects, aes(r, y, group = trait)) +
  geom_density_ridges(fill = "#C8E1EB", colour = NA, scale = 0.72,
                      from = -0.5, to = 0.6) +
  geom_vline(xintercept = 0, colour = ink, linewidth = 0.6) +
  geom_point(shape = "|", size = 3.5, colour = slate) +
  geom_segment(data = stats, aes(x = low, xend = high, y = y - 0.12, yend = y - 0.12),
               inherit.aes = FALSE, colour = petrol, linewidth = 1.8) +
  geom_point(data = stats, aes(x = mid, y = y - 0.12), inherit.aes = FALSE,
             colour = petrol, size = 3) +
  geom_text(data = stats, aes(x = -0.48, y = y + 0.28, label = paste0("n=", count)),
            inherit.aes = FALSE, hjust = 0, colour = slate, size = 3.9) +
  facet_wrap(~measure, labeller = as_labeller(headers)) +
  scale_x_continuous(breaks = seq(-0.4, 0.6, 0.2), limits = c(-0.5, 0.62)) +
  scale_y_continuous(breaks = 1:5, labels = levels(effects$trait),
                     expand = expansion(add = c(0.32, 0.85))) +
  labs(title = "Personality and collaboration at work",
       subtitle = "Each tick marks one Pearson correlation. Counts refer to estimates\nafter filtering. The vertical line marks zero correlation.",
       x = "Pearson correlation", y = NULL,
       caption = "Dots show medians. Bars run from the 25th to the 75th percentile.\nNeuroticism scores are reversed to match emotional stability.\nSource  metaBus. These are unweighted distributions of observed effects.") +
  style + theme(panel.spacing = grid::unit(1.4, "lines"),
                axis.text.x = element_text(size = 11))

```

![There are 77 interaction estimates and 25 networking estimates. Most correlations are small. Each row shows the observed correlations, their median and interquartile range.](./collaboration-and-personality/unnamed-chunk-1-1.png)

As can be seen from the graphs above, the relationship between personality and the amount of interaction and networking behavior goes in the expected direction. Agreeable, open, and extraverted employees and to some extent also conscientious and emotionally stable employees tend to engage more in interactions with others and in networking. However, the relationships found are relatively weak. The middle 80% of observed effects range from an absolute value of .02 to .24, so across the studies shown, small effects prevail. And even in the case of the strongest effect (*r* = .38), personality “explains” only 14% of the variability in the networking behavior. There is therefore ample scope for the influence of a range of other factors.

How about you? Are you able to engage in interactions and networking in a way that supports your career, work performance, or other positive outcomes, perhaps despite your natural tendencies due to your personality setup? Feel free to share your experience and thoughts in the comments. Btw, you can find interesting information on this topic in the excellent book [8 Steps to High Performance](https://www.amazon.com/Steps-High-Performance-Change-Ignore/dp/163369397X) by [Marc Effron](https://www.linkedin.com/in/effron/), specifically in chapters 4 and 6.  

**Caveat:** The graphs represent only a simple summary of the effects observed in the selected studies, not a proper meta-analysis. If you're interested in the specific analysis steps and choices behind the graphs shown, you can check the code above or go to my [GitHub page](https://github.com/lstehlik2809/Personality-interaction-and-networking).

<!-- RELATED:BEGIN -->
## Related notes
- [[personality-and-work-engagement|Putting the "ideal" personality for high work engagement in a broader context]]
- [[big-five-personality-and-earnings|Link between the Big Five personality traits and earnings]]
- [[job-personality-fit|Do people’s personalities vary across different jobs?]]
- [[self-awareness-and-personality|Does your personality interfere with your self-awareness?]]
- [[life-success-personality-profiles|The Big Five and different ways of succeeding]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2022-09-17-collaboration-and-personality/) on my blog.
