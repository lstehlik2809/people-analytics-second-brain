---
title: Are back-to-back meetings for good or bad?
description: A short post about the practice of back-to-back meetings and how to determine when it's for bad and when it's rather for good.
date: '2022-09-17'
tags:
- meetings
- time-management
- r
original: https://blog-about-people-analytics.netlify.app/posts/2022-09-17-back-to-back-meetings/
---

"Context, Context, Context" could be the headline of this post.

When we address the issue of good meeting habits with [our](https://www.timeisltd.com/) clients, the length of breaks between successive meetings is one of the first metrics we focus on.

As many of you probably know from your firsthand experience, consecutive meetings with no breaks, a.k.a. **back-to-back meetings**, have many detrimental effects, from [overload and exhaustion](https://www.microsoft.com/en-us/worklab/work-trend-index/brain-research) to not being adequately prepared for subsequent meetings and [arriving late](https://bpspsychub.onlinelibrary.wiley.com/doi/abs/10.1111/joop.12183) to them.

As useful as the above metric is, it does not tell the whole story and can lead to invalid conclusions and see a problem where there is none. Data from one of our teams illustrates this well.

```r
library(tidyverse)

# These are gaps between meetings, then two views of the same 72 runs.
read_counts <- function(file, panel) {
  read_delim(file, delim = ";", col_names = c("bin", "n"),
             skip = 1, col_types = "cd") %>%
    mutate(panel = panel, share = n / sum(n), first = row_number() == 1)
}

gaps <- read_counts("timeisltd-chart1.csv", "Time between meetings  /  264 gaps")
runs <- read_counts("timeisltd-chart2.csv", "Meetings per run  /  72 runs")
duration <- read_counts("timeisltd-chart3.csv", "Total time per run  /  72 runs")

# Use the interval order in each source table, including open-ended bins.
counts <- bind_rows(gaps, runs, duration) %>%
  mutate(panel = fct_inorder(panel),
         bin = str_replace_all(bin, c(" Min" = " min", "-" = "–")),
         bin = fct_rev(fct_inorder(bin)),
         label = sprintf("%.0f%%  (%d)", 100 * share, n))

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

ggplot(counts, aes(share, bin)) +
  geom_col(aes(fill = first), width = 0.62) +
  geom_text(aes(label = label, fontface = if_else(first, "bold", "plain")),
            hjust = 0, nudge_x = 0.015, size = 4.2, colour = ink) +
  facet_wrap(~panel, ncol = 1, scales = "free_y") +
  scale_fill_manual(values = c("FALSE" = slate, "TRUE" = teal), guide = "none") +
  scale_x_continuous(breaks = seq(0, .75, .25), limits = c(0, .94),
                     labels = scales::label_percent(), expand = c(0, 0)) +
  labs(title = "Most back-to-back runs stopped at two meetings",
       subtitle = "One team at Time is Ltd.  ·  Share of cases (count)",
       x = NULL, y = NULL,
       caption = "A run is a series of two or more meetings without a break.") +
  style + theme(panel.grid.major.y = element_blank(),
                panel.spacing.y = grid::unit(13, "pt"))

```

![In one team, 97 of 264 gaps had no break. Of 72 back-to-back runs, 54 consisted of just two meetings and 30 lasted 31 to 60 minutes.](./back-to-back-meetings/unnamed-chunk-1-1.png)

Based purely on the time between successive meetings, we could conclude that a given team suffers from an unhealthy frequency of back-to-back meetings, as in more than a third of cases, there is no break between meetings. However, if we look at how long the series of back-to-back meetings tend to be (in 75% of cases it's only 2 meetings in a row) and how much time people spend in them (in 42% of cases it’s between 31-60 minutes and in 30% of cases it’s between 61-90 minutes), then the resulting picture is less pessimistic and more indicative of a rather healthy level of effort to protect time for **focused work** by **batching** meetings into short blocks that do not come at the cost of exhausting people and making meetings less effective.

What is your approach to back-to-back meetings? Do you try to always have at least a 5-minute buffer between two consecutive meetings? And how successful are you at this? Are you aware of situations where it is appropriate to batch meetings into tight blocks without breaks? And do you have a limit on how many meetings to put in a row? Feel free to share your thoughts and experiences in the comments.

<!-- RELATED:BEGIN -->
## Related notes
- [[meeting-planning|Fighting meeting overload]]
- [[large-and-recurring-meetings|Where to look first when considering meeting reset?]]
- [[meeting-matrix|Eisenhower matrix for meetings]]
- [[timeboxing|Timeboxing. Does it really work?]]
- [[makers-and-managers-schedule|Makers' schedule and managers' schedule in collaboration data]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2022-09-17-back-to-back-meetings/) on my blog.
