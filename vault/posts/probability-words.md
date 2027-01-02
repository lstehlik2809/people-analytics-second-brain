---
title: How do we perceive probability words?
description: Have you ever wondered exactly how much chance of success people give a project when they say they believe in it? If so, then you may find this post useful, as it attempts to answer that question at least in part with data.
date: '2022-01-18'
tags:
- statistics
- cognitive-science
- communication
- r
original: https://blog-about-people-analytics.netlify.app/posts/2022-01-18-probability-words/
---

Nowadays - probably also due to the Covid pandemic and the associated predictions - we are more and more frequently encountering various probabilistic statements, but these are often expressed not in terms of precise numerical probabilities, but in terms of relatively vague probability words such as "probably", "maybe", "unlikely", etc.

Since people may imagine different probabilities under these words, it would be useful to have something like a glossary to help us decipher these words and indicate what people usually mean when they use them.

Fortunately, there are some studies that examine what numerical probabilities people typically associate with probability words.

For this purpose, I used a collection of 123 responses to the [Wade Fagen-Ulmschneider's internet survey](https://github.com/wadefagen/datasets/tree/master/Perception-of-Probability-Words) and created two similar graphs based on them. The first shows the distribution of the numerical probabilities that people associate with each word, and these are sorted in the graph by the median value of the corresponding probability in descending order. The second graph then differs only in that the words are sorted by the size of the interquartile range in descending order.

```r
library(tidyverse)
library(ggridges)
library(patchwork)

# Read the local copy or download the article's source data.
data_file <- function(name) {
  if (file.exists(name)) return(name)
  path <- tempfile(fileext = paste0(".", tools::file_ext(name)))
  base <- "https://blog-about-people-analytics.netlify.app/posts/2022-01-18-probability-words/"
  download.file(paste0(base, name), path, mode = "wb", quiet = TRUE)
  path
}

survey <- read_csv(data_file("survey-results.csv"), show_col_types = FALSE)
responses <- survey %>%
  dplyr::select('"Almost Certain"':'"Chances are Slight"') %>%
  pivot_longer(everything(), names_to = "word", values_to = "p") %>%
  mutate(word = str_remove_all(word, '"'))
stopifnot(nrow(responses) == 123 * 17, all(between(responses$p, 0, 100)))
stats <- responses %>%
  group_by(word) %>%
  summarise(mid = median(p), low = quantile(p, 0.25), high = quantile(p, 0.75),
            spread = IQR(p), .groups = "drop") %>%
  mutate(example = word %in% c("Probably", "Unlikely"))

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

# The same answers appear twice. Only their order changes.
ridges <- function(order_by, heading, explanation) {
  rows <- stats %>% arrange({{ order_by }}, word) %>% mutate(y = row_number())
  answers <- left_join(responses, rows, by = "word")
  ggplot(answers, aes(p, y, group = word)) +
    geom_density_ridges(aes(fill = example), scale = 0.76, colour = NA,
                        from = 0, to = 100, panel_scaling = TRUE) +
    geom_point(shape = "|", size = 2.1, colour = slate, alpha = 0.32) +
    geom_segment(data = rows, aes(x = low, xend = high, yend = y, colour = example),
                 linewidth = 1.6) +
    geom_point(data = rows, aes(x = mid, fill = example), shape = 21,
               colour = ink, stroke = 0.9, size = 2.7) +
    geom_text(data = rows, aes(x = 115, label = paste0(mid, "%"), colour = example),
              size = 4.2, fontface = "bold") +
    geom_text(data = rows, aes(x = 140, label = spread, colour = example),
              size = 4.2, fontface = "bold") +
    scale_fill_manual(values = c("FALSE" = "#C8E1EB", "TRUE" = "#E8AE8E")) +
    scale_colour_manual(values = c("FALSE" = petrol, "TRUE" = rust)) +
    scale_y_continuous(breaks = rows$y, labels = rows$word,
                       expand = expansion(add = c(0.4, 1))) +
    scale_x_continuous(breaks = seq(0, 100, 25), labels = function(x) paste0(x, "%"),
                       sec.axis = dup_axis(breaks = c(115, 140), labels = c("Median", "IQR")),
                       limits = c(-2, 150), expand = expansion(0)) +
    labs(title = heading, subtitle = explanation, x = NULL, y = NULL) +
    style + theme(axis.text.x.top = element_text(face = "bold", colour = ink),
                  plot.subtitle = element_text(margin = margin(b = 4)))
}

first <- ridges(mid, "Which words suggest a higher probability?",
                "Sorted by median. Each tick is one answer. The dot marks the median.\nThe bar spans the middle 50% of answers. IQR is its width in percentage points.")
second <- ridges(spread, "Which words leave the most room for doubt?",
                 "Sorted by interquartile range (IQR). A wider bar means more disagreement.\nThe same two examples, Probably and Unlikely, are highlighted in both panels.") +
  labs(caption = "Source  Wade Fagen-Ulmschneider’s online survey, 123 responses per phrase.")
first / second

```

![The same 123 responses per phrase are ordered first by median probability and then by interquartile range. Dots show medians and bars cover the middle half of responses. Probably and Unlikely are highlighted.](./probability-words/unnamed-chunk-1-1.png)

The first graph can thus help us to use the right word, which in the mind of the other person is most likely to evoke the same probability we want to express. The second graph can then help us to identify the most noisy probability words, for which we will know to ask for a more precise definition because we will be aware that people may imagine very different probabilities under these words.

How about your perception of probability words? Is there anything in the graphs that surprised you? Would you expect differences between cultures? And what about other demographics? Btw, the original dataset also includes some demographic variables such as age, gender, and education level, so I'll probably come back to this question in a future post.

<!-- RELATED:BEGIN -->
## Related notes
- [[probability-words-humans-vs-ai|Probability words: humans vs. AI]]
- [[probability-of-comments-in-a-survey|What makes people more likely to comment on a question in an employee survey?]]
- [[visual-inference-statistics|Visual statistical inference]]
- [[quantitative-intuition|What does the Chinese national football team have to do with People Analytics?]]
- [[coincidence-or-evidence|When does a coincidence become evidence?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2022-01-18-probability-words/) on my blog.
