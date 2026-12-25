---
title: Sentiment analysis of employee survey comments using zero-shot classification
description: An attempt to validate a zero-shot sentiment classification.
date: '2023-10-24'
tags:
- text-analytics
- employee-survey
- machine-learning
- r
- python
original: https://blog-about-people-analytics.netlify.app/posts/2023-10-24-sentiment-analysis-validation/
---

Recently, I experimented with [zero-shot classification](https://huggingface.co/tasks/zero-shot-classification) - a machine learning task where the model classifies data into categories it hasn't encountered during training - to determine the sentiment of comments from an employee survey (positive, negative, mixed, neutral).

I chose this approach as an alternative to the traditional [lexicon and rule-based NLTK sentiment analyzer](https://realpython.com/python-nltk-sentiment-analysis/). Using the transformer architecture of the model (bart-large-mnli from Facebook), I aimed to capture context from entire comments when gauging their sentiment. I admit that I had some doubts because the model wasn't specifically trained for sentiment analysis. Instead, it generalizes its understanding from the MNLI tasks to deduce sentiments.

Fortunately, each comment was tied to specific statements that also received ratings on a standard 0-10 scale. This allowed me to cross-reference the sentiment classification with the ratings people assigned to these statements.

So, how did the model do? As the attached chart shows, the average sentiment classification probability is pretty compellingly consistent with the ratings on the standard scale.

```r
library(tidyverse)

ratings <- read_csv("./mydata.csv", show_col_types = FALSE) %>%
  filter(!is.na(Score))
ends <- ratings %>%
  filter(Score == 10) %>%
  mutate(label_y = case_when(
    sentiment_category == "Mixed" ~ 0.226,
    sentiment_category == "Neutral" ~ 0.150,
    TRUE ~ avg_sentiment_score
  ))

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

ggplot(ratings, aes(Score, avg_sentiment_score, colour = sentiment_category)) +
  geom_line(linewidth = 1.15) +
  geom_point(aes(shape = sentiment_category), size = 2.8) +
  geom_segment(data = ends, aes(xend = 10.65, yend = label_y), linewidth = 0.55) +
  geom_text(data = ends, aes(x = 10.8, y = label_y, label = sentiment_category),
            hjust = 0, fontface = "bold", size = 4.5) +
  scale_colour_manual(values = c(Positive = teal, Negative = "#AF471F",
                                 Mixed = "#69479B", Neutral = slate)) +
  scale_shape_manual(values = c(Positive = 16, Negative = 17, Mixed = 15, Neutral = 18)) +
  scale_x_continuous(breaks = 0:10, limits = c(-0.2, 13.25), expand = c(0, 0)) +
  scale_y_continuous(breaks = (0:6) / 10, labels = scales::label_percent(),
                     limits = c(0, 0.6), expand = c(0, 0.012)) +
  labs(title = "Positive sentiment leads at ratings of 9 and 10",
       subtitle = "Average probability the model assigns to each sentiment",
       x = "Survey item rating", y = NULL) +
  style +
  theme(legend.position = "none", panel.grid.major.x = element_blank())
```

![Mixed sentiment leads at ratings 1 through 8. Positive sentiment rises from 20% at 8 to 38% at 9 and 55% at 10.](./sentiment-analysis-validation/unnamed-chunk-1-1.png)

Seems like I can add another useful tool to my toolbox. If you are interested in trying it out, you can use a short code snippet below for it.


```python
import pandas as pd
from transformers import pipeline

# sentiment analysis with zero-shot classification using the facebook/bart-large-mnli model
sentiment_classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
comments = df['comments'].to_list()
# defining the candidate labels 
candidate_labels = ["positive", "negative", "neutral", "mixed"]
# setting the hypothesis template
hypothesis_template = "The sentiment of this employee feedback is {}."
# estimating the sentiment labels
prediction = sentiment_classifier(comments, candidate_labels, hypothesis_template=hypothesis_template)
prediction = pd.DataFrame(prediction)
# creating columns with predicted sentiment (label with the highest probability) and sentiment scores for individual labels  
df['sentiment_label'] = prediction['labels'].apply(lambda x: x[0])
df['sentiment_score_positive'] = prediction.apply(lambda x: x['scores'][x['labels'].index('positive')], axis=1)
df['sentiment_score_negative'] = prediction.apply(lambda x: x['scores'][x['labels'].index('negative')], axis=1)
df['sentiment_score_neutral'] = prediction.apply(lambda x: x['scores'][x['labels'].index('neutral')], axis=1)
df['sentiment_score_mixed'] = prediction.apply(lambda x: x['scores'][x['labels'].index('mixed')], axis=1)

```

<!-- RELATED:BEGIN -->
## Related notes
- [[employee-feedback-analysis-using-openai|Employee feedback analysis using tools from OpenAI]]
- [[probability-of-comments-in-a-survey|What makes people more likely to comment on a question in an employee survey?]]
- [[topic-analysis-with-genai|Creating new candidate topic labels on the fly during topic analysis with GenAI]]
- [[latent-class-analysis|Latent Class Analysis of responses from employee surveys]]
- [[rebuilding-a-survey-with-the-help-of-nlp-tools|Rebuilding an employee survey with the help of NLP tools]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-10-24-sentiment-analysis-validation/) on my blog.
