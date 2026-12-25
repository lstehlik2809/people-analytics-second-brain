---
title: Tabular Foundation Models in People Analytics?
description: Exploring whether TFMs can make predictive People Analytics easier - with a small browser app to try them out.
date: '2026-11-24'
tags:
- machine-learning
- employee-turnover
- people-analytics-practice
- web-apps
original: https://blog-about-people-analytics.netlify.app/posts/2026-11-24-tabular-foundation-models-in-people-analytics/
---

I’ve been seeing papers and posts about tabular foundation models (TFMs) for a while. They sounded interesting, but that was about as far as I got.

I read a bit more about them recently, and it struck me that they might be useful for the sort of data we often work with in People Analytics. I was thinking especially of self-service, where someone might know their HR data well and have little experience with feature engineering or tuning hyperparameters for traditional ML models.

A few potential advantages stood out:

- **No dataset-specific model training required.** With in-context TFMs, you provide rows where you already know the outcome, and the pretrained model uses those examples to predict outcomes for new rows without changing its weights.
- **Strong performance on small and medium-sized tables.** TabPFN’s 2025 [Nature paper](https://www.nature.com/articles/s41586-024-08328-6?utm_source=chatgpt.com) reported better predictive performance overall than tuned ML baselines on datasets with up to 10,000 rows and 500 features. That’s the scale I had in mind, though [newer versions](https://priorlabs.ai/technical-reports/tabpfn-3) have been tested on much bigger tables too.
- **Can help when labeled examples are scarce.** Models such as TabPFN and Kumo Tabular are pretrained on millions of synthetic prediction tasks. This gives them an inductive bias that can help them generalize from relatively few labeled examples.
- **Strong out-of-the-box performance.** TFMs such as TabPFN can perform well without dataset-specific hyperparameter tuning.
- **Less manual data preparation.** Some TFMs handle categorical features and missing values automatically, so you don’t have to manually encode fields like job role or department or impute missing values.
- **Nonlinear relationships and interactions.** The model can pick these up without you having to specify them up front.

Some of these advantages are shared with other ML methods, but what caught my attention was the combination of **good predictions from a modest HR dataset and less model-specific setup.**

Of course, making the modeling part easier doesn’t remove the need for careful problem framing, predictor selection, checking for data leakage, and proper out-of-sample evaluation. Still, I wondered whether TFMs could lower the technical barrier to getting a useful first predictive model.

To get a better feel for this, I built a small browser app using the familiar fictional IBM employee dataset. You choose what to predict and which columns to use, then compare a TFM (NVIDIA’s Kumo Tabular Small) with Random Forest and logistic or linear regression on the same test rows.

<a href="https://lstehlik2809.github.io/people-analytics-model-lab/" target="_blank" rel="noopener">![Of 47 people who left, Kumo identifies 11 in its top 20, logistic regression 10 and Random Forest 12. The demo also compares results with and without overtime.](./tabular-foundation-models-in-people-analytics/linkedin-post-demo.gif)</a>

I started with employee turnover. All three models got 85% of the 294 test cases right. Sounds pretty good until you realize I could have gotten 84% right by predicting that everybody would stay. 😅

So I tried a slightly different question. If I took the 20 employees each model thought were most likely to leave, how many of the 47 people who actually left would I find on each list?

11 with Kumo, 10 with logistic regression and 12 with Random Forest. Picking 20 people at random, I’d expect to find about 3.

Interestingly, Kumo came out on top when I used average precision (50.7%), which takes the whole ranking into account. Then I left overtime out of the predictors and reran the comparison on the same test cases. Kumo dropped to 31.1%, slightly behind logistic regression (32.1%).

That’s just one split of a small, fictional dataset. You can play with the size of the list or set a cutoff for the scores right away. If you want to try your own combination of predictors or repeat the comparison on nine more splits, the models run in your browser. The first run downloads about 120 MB for the model.

If you’re interested, give it a try here 👉 [People Analytics Model Lab](https://lstehlik2809.github.io/people-analytics-model-lab/)

I’m new to TFMs, so I’m curious what others have found. If you’ve tried them in People Analytics, what’s worked for you? What would you suggest I try next?

<!-- RELATED:BEGIN -->
## Related notes
- [[bayes-in-your-browser|Bayes in your browser]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
- [[people-analytics-that-comes-to-you|People Analytics that comes to you]]
- [[decision-tree-foldback|What probability would change your mind about Sam?]]
- [[econml-and-employee-attriton|How to get causal interpretation for the Employee Attrition dataset?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-11-24-tabular-foundation-models-in-people-analytics/) on my blog.
