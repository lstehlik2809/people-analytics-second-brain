---
title: Fighting meeting overload
description: One of the most effective ways to fight meeting overload is to better plan meetings in terms of the time we spend in them. Let's look at how data can tell us how much room for improvement we have in this area.
date: '2022-01-30'
tags:
- meetings
- time-management
- r
original: https://blog-about-people-analytics.netlify.app/posts/2022-01-30-meeting-planning/
---

One of the recommended ways to save time in meetings is to plan them better in terms of the time we allocate for them. As in other activities, even here the well-known [Parkinson's rule](https://en.wikipedia.org/wiki/Parkinson%27s_law) applies that "work expands so as to fill the time available for its completion." When this is combined with the automatic use of default meeting lengths, it leads to spending more time in meetings than is necessary.

For this reason, [Steven Rogelberg](https://www.linkedin.com/in/rogelberg/) suggests in his book [The Surprising Science of Meetings](https://www.amazon.com/Surprising-Science-Meetings-Lead-Performance/dp/0190689218) that all meeting times should be reduced by 5-10 percent by default.

To assess whether you have room for improvement in this regard, it is useful to compare actual and planned meeting lengths. For illustration, the attached chart shows the distribution of the typical differences between actual and planned meeting lengths for each of our teams organizing online meetings over the course of a year. It clearly shows that a large proportion of teams are organizing meetings longer than necessary, by an average of 4 minutes. So in the case of our company [Time is Ltd.](https://www.timeisltd.com/), there definitely seems to be room for implementing Steven Rogelberg's suggestion.

```r
library(tidyverse)

# Download the original meeting-level data if they are not in the working directory.
path <- "tardiness.rds"
if (!file.exists(path)) {
  path <- tempfile(fileext = ".rds")
  download.file(
    "https://raw.githubusercontent.com/lstehlik2809/People_Analytics_Blog/master/_posts/2022-01-30-meeting-planning/tardiness.rds",
    path, mode = "wb", quiet = TRUE
  )
}
meetings <- readRDS(path)
stopifnot(all(is.finite(meetings$tardiness)))

# Each dot is one meeting. Bin by two minutes, keeping zero as a boundary.
dots <- meetings %>%
  mutate(midpoint = 2 * floor(tardiness / 2) + 1,
         direction = if_else(tardiness < 0, "Shorter", "Longer")) %>%
  group_by(midpoint) %>%
  mutate(position = row_number()) %>%
  ungroup()
stopifnot(!any(meetings$tardiness == 0))
shorter <- sum(meetings$tardiness < 0)
longer <- sum(meetings$tardiness > 0)
average <- mean(meetings$tardiness)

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

ggplot(dots, aes(midpoint, position)) +
  geom_vline(xintercept = 0, colour = ink, linewidth = 0.6) +
  geom_point(aes(colour = direction), size = 2.45) +
  scale_colour_manual(values = c(Shorter = petrol, Longer = "#AD491C")) +
  annotate("text", x = -17, y = max(dots$position) + 3.5,
           label = sprintf("%d shorter than planned", shorter),
           colour = petrol, fontface = "bold", size = 4.1) +
  annotate("text", x = 8.5, y = max(dots$position) + 3.5,
           label = sprintf("%d longer", longer),
           colour = "#AD491C", fontface = "bold", size = 4.1) +
  scale_x_continuous(breaks = seq(-40, 15, 5), limits = c(-41, 16),
                     labels = scales::label_number(style_positive = "plus")) +
  scale_y_continuous(breaks = NULL, expand = expansion(add = c(1, 2))) +
  labs(title = sprintf("%d of %d meetings were shorter than planned", shorter, nrow(meetings)),
       subtitle = sprintf("Meetings lasted %.1f minutes less than planned on average.",
                          abs(average)),
       x = "Actual minus planned meeting length (minutes)", y = NULL,
       caption = "Each dot is one meeting. Differences are grouped in 2-minute intervals.") +
  style +
  theme(legend.position = "none", panel.grid.major = element_blank(),
        axis.line.x = element_line(colour = "#9EADB6"))

```

![Each dot is one meeting. Of 165 meetings, 120 were shorter than planned and 45 were longer. The mean difference was minus four minutes.](./meeting-planning/unnamed-chunk-1-1.png)

It is also worth noting the reverse situation where meetings take longer than planned, as a late end to one meeting becomes a late start to the next meeting.

How do you feel about finishing meetings too early or too late? Are both similarly unpleasant for you? And isn't actually having a shorter meeting than planned something positive?

<!-- RELATED:BEGIN -->
## Related notes
- [[large-and-recurring-meetings|Where to look first when considering meeting reset?]]
- [[back-to-back-meetings|Are back-to-back meetings for good or bad?]]
- [[meeting-matrix|Eisenhower matrix for meetings]]
- [[meetings-improvement|How to improve effectiveness of meetings?]]
- [[ineffective-meetings|Why are meetings in/effective?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2022-01-30-meeting-planning/) on my blog.
