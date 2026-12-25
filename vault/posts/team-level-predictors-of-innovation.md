---
title: Team-level predictors of innovation at work
description: Team processes seem to beat team composition and structure when it comes to innovation at work.
date: '2023-06-22'
tags:
- innovation
- teams
- meta-analysis
original: https://blog-about-people-analytics.netlify.app/posts/2023-06-22-team-level-predictors-of-innovation/
---

At least this is suggested by an interesting [meta-analysis of team-level predictors of innovation at work](https://www.researchgate.net/publication/26762638_Team-Level_Predictors_of_Innovation_at_Work_A_Comprehensive_Meta-Analysis_Spanning_Three_Decades_of_Research) by Hülsheger, Anderson, & Salgado (2009).

```r
library(tidyverse)

# Read the local copy or download the article's source data.
data_file <- function(name) {
  if (file.exists(name)) return(name)
  path <- tempfile(fileext = paste0(".", tools::file_ext(name)))
  base <- "https://blog-about-people-analytics.netlify.app/posts/2023-06-22-team-level-predictors-of-innovation/"
  download.file(paste0(base, name), path, mode = "wb", quiet = TRUE)
  path
}

data <- readxl::read_xlsx(data_file("metaAnalysisResults.xlsx"))

estimates <- data %>%
  mutate(area = factor(area, c("Team process", "Team composition and structure")))
stopifnot(nrow(estimates) == 15, with(estimates, all(l95 <= rho & rho <= h95)))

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

ggplot(estimates, aes(rho, fct_reorder(str_wrap(variable, 26), rho))) +
  geom_vline(xintercept = 0, colour = ink, linewidth = 0.6) +
  geom_errorbar(aes(xmin = l95, xmax = h95), width = 0.23,
                colour = slate, linewidth = 0.65) +
  geom_point(aes(colour = rho < 0), size = 3.1) +
  geom_text(aes(label = if_else(rho == 0, "0.00", sprintf("%+.3f", rho)),
                colour = rho < 0), x = 0.96, hjust = 1, size = 4.4, fontface = "bold") +
  scale_colour_manual(values = c("TRUE" = rust, "FALSE" = petrol)) +
  scale_x_continuous(limits = c(-0.4, 0.97), breaks = seq(-0.4, 0.6, 0.2),
                     expand = expansion(add = 0.01)) +
  facet_wrap(~area, ncol = 1, scales = "free_y", space = "free_y") +
  labs(title = "Team processes and innovation at work", subtitle = "Vision, external communication and support for innovation have the\nlargest estimates. Their 95% confidence intervals overlap.",
       x = "Corrected mean correlation", y = NULL,
       caption = "Points show corrected correlations with innovation. Bars show 95% confidence\nintervals. Source  Hülsheger, Anderson & Salgado (2009), doi.org/10.1037/a0015978") +
  style +
  theme(strip.background = element_rect(fill = "#EBF3F6", colour = NA),
        strip.text.x = element_text(hjust = 0, face = "bold", colour = petrol,
                                    margin = margin(5, 4, 5, 5)),
        panel.spacing.y = grid::unit(0.65, "lines"),
        axis.text.y = element_text(lineheight = 0.95))

```

![Vision (+0.493), external communication (+0.475) and support for innovation (+0.470) have overlapping 95% confidence intervals. The plot separates processes from team composition and structure.](./team-level-predictors-of-innovation/unnamed-chunk-1-1.png)

If that's true, not sure whether it's good news or bad news for companies' innovation initiatives. Is it easier to change processes or team composition? I expect there will be a lot of "it depends" 😉 What do you think?

<!-- RELATED:BEGIN -->
## Related notes
- [[team-design-creativity-innovation|How should teams be designed to be creative and innovative?]]
- [[reflective-and-intuitive-thinking-styles|Reflective and intuitive thinking styles]]
- [[cognitive-diversity|Can there be too much cognitive diversity in teams?]]
- [[tas-c-suit-teams|Insights from the Team Assessment Survey results of C-suite teams]]
- [[instrumental-and-expressive-networks|Not all workplace relationships are created equal when it comes to retaining talent]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-06-22-team-level-predictors-of-innovation/) on my blog.
