---
title: Can genAI help people managers lead better?
description: Sharing results from testing genAI’s leadership judgment.
date: '2025-09-22'
tags:
- generative-ai
- leadership-and-management
- decision-making
- ai-at-work
- r
original: https://blog-about-people-analytics.netlify.app/posts/2025-09-22-genai-and-leadership-judgement/
---

Many of us have probably read about recent [OpenAI research](https://go.sparkpostmail2.com/f/a/2coy4p_7T3W9fFCvydrRxA~~/AAA-fBA~/SrWxfCzqkYIc4YBJbUbAcKC1heZK5iLCyQsE-BKLz5oLGJBugTP8-oWsMWMPo6mGTQFbvhUFGRY3qhVAmCLhEOkN9ijhDjGtO_0yfkjWxeCCZfeAMyUmEuSFgFCNsAcqrU-LvdmeplQkrvKnoJPh3Kc1t4ejHe9lGQUoP_UEdzNlbsl6rMBJlLXlr5SYECoCEUSth9AdamjpMrCzNT5HQHexqveh27VgiSIXdCNi_Vo~) on how customers are using their tool. The study found, among other things, that asking for information or advice to support decision-making is the single biggest use case, making up 49% of all user interactions.

That got me wondering: how good could genAI be at helping managers make better decisions about their teams?

To get a more tangible sense of this, I put ChatGPT-5 (in thinking mode) through the *Leadership Judgement Indicator* (LJI) - a well-known situational judgment test that presents people-related decision-making scenarios, offers several possible solutions, and asks respondents to rate how adequate those solutions are. (And for the psychometricians out there: I ran the test in temporary chat mode, so nothing was saved or used to train OpenAI’s models - lowering the risk of the test material being exposed 🫡)

For those who don’t know the tool, it’s based on the theory that leadership effectiveness depends on the ability to adapt decision-making styles to the situation, the task, and the people involved. Specifically, it assumes that…

* no single leadership style is always best,
* context drives effectiveness, and
* effective leaders must flex across various styles, even when they don’t come naturally to them.

<div style="text-align:center">

![](./genai-and-leadership-judgement/lji_model.png)

*Leadership decision-making model behind the LJI.*

</div>

<br>

So how did genAI do compared to human managers?

* It leaned much more often toward a consultative style, and less often - though still within the broader norm - toward the other three styles: delegative, consensual, and directive.
* Its judgment quality was high when choosing directive and especially consultative styles. For consensual and delegative styles, it showed average judgment quality.
* Overall leadership adequacy landed in the upper part of the broader norm - so pretty solid results, though not exceptional. Personally, I thought it’d do much better.
* Interestingly, it performed about the same even after being given a short description of the LJI model’s principles of effective leadership.

```r
library(tidyverse)

# Read the local copy or download the article's source data.
data_file <- function(name) {
  if (file.exists(name)) return(name)
  path <- tempfile(fileext = paste0(".", tools::file_ext(name)))
  base <- "https://blog-about-people-analytics.netlify.app/posts/2025-09-22-genai-and-leadership-judgement/"
  download.file(paste0(base, name), path, mode = "wb", quiet = TRUE)
  path
}

data <- readxl::read_xlsx(data_file("leadership_scores.xlsx"))

scores <- data %>%
  filter(section %in% c("Preference Scores", "Appropriateness Scores"),
         metric != "Overall leadership adequacy") %>%
  mutate(style_name = str_to_sentence(str_extract(metric, "[a-z]+(?= style)")),
         style_name = factor(style_name, rev(c("Directive", "Consultative",
                                              "Consensual", "Delegative"))),
         measure = factor(section, c("Preference Scores", "Appropriateness Scores"),
                          c("Preference", "Adequacy")),
         focus = style_name == "Consultative")
stopifnot(nrow(scores) == 8, !anyNA(scores$style_name))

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

ggplot(scores, aes(normed_value, style_name)) +
  annotate("rect", xmin = -1, xmax = 1, ymin = -Inf, ymax = Inf, fill = "#C8E1EB") +
  geom_vline(xintercept = 0, colour = slate, linewidth = 0.5) +
  geom_point(aes(colour = focus, shape = focus), size = 3.6) +
  geom_text(aes(label = sprintf("%+.1f", normed_value), colour = focus,
                hjust = if_else(normed_value > 0, -0.32, 1.32)),
            fontface = "bold", size = 4.7) +
  scale_colour_manual(values = c("TRUE" = petrol, "FALSE" = "#435969")) +
  scale_shape_manual(values = c("TRUE" = 18, "FALSE" = 16)) +
  scale_x_continuous(limits = c(-3.35, 3.35), breaks = -3:3) +
  facet_wrap(~measure) +
  labs(title = "ChatGPT-5 favored a consultative style",
       subtitle = "Preference measures how often the model chose a style.\nAdequacy measures how well its choices fit the situation.",
       x = "Standardized score (z)", y = NULL,
       caption = "Shading spans one standard deviation on either side of the managers’\nmean (z = −1 to +1). One run of the Leadership Judgement Indicator.") +
  style +
  theme(panel.grid.major.x = element_blank(), panel.spacing = grid::unit(1.5, "lines"))

# Save a copy if needed.
# ggsave("lji_genai.png", width = 6.9, height = 4.95, dpi = 192)

```

The possible takeaway? With full awareness of the obvious limitations of this small “experiment” (one model, one benchmark, one run, no special prompt engineering, etc.), it might suggest that current genAI isn’t bad at leadership judgment, but it’s not exceptional either. At the same time, it may be biased toward certain styles (“safe” and socially desirable consultation) and have blind spots (like situations requiring shared ownership and distributed accountability). If that’s true, it could have implications both for how managers should use it and for how the models should be fine-tuned if they’re meant for this specific purpose at scale.

## Figures

![Consultative style scored +2.1 for preference and +1.5 for adequacy. Shading spans z-scores from minus one to plus one.](./genai-and-leadership-judgement/unnamed-chunk-1-1.png)

<!-- RELATED:BEGIN -->
## Related notes
- [[causal-impact-of-leadership-skills|Novel way to measure leadership skills via causal inference (and AI)?]]
- [[manager-effect-lab|Good manager or lucky team?]]
- [[ai-powered-data-exploration-assistant|Testing my GenAI skepticism]]
- [[chatgpt-and-employee-feedback|Using ChatGPT to summarize and explore employee feedback?]]
- [[gpt4-and-e-b-hrm-practices|GPT-4's performance in the knowledge test of evidence-based HRM practices]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2025-09-22-genai-and-leadership-judgement/) on my blog.
