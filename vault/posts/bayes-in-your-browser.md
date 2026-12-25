---
title: Bayes in your browser
description: Running Bayesian models for people analytics without a model-fitting server.
date: '2026-10-27'
tags:
- bayesian-statistics
- regression-analysis
- multilevel-modeling
- teaching-tools
- web-apps
original: https://blog-about-people-analytics.netlify.app/posts/2026-10-27-bayes-in-your-browser/
---

I know I’m a little bit late to the party, but I only recently learned that you can run Bayesian analyses directly in a web browser, including complex regression models whose posteriors we approximate through sampling.

What caught my attention was the possibility of building small, accessible data products with Bayesian analyses, without maintaining an expensive backend to fit the models.

This seems especially useful for people analytics, where we often work with relatively small datasets. With a suitable model and defensible priors, we can bring in relevant prior knowledge and express uncertainty in quantities people actually care about. Small samples still leave us with uncertainty, of course, and make our assumptions matter more.

To try this out, I built a [small site](https://lstehlik2809.github.io/bayes-in-your-browser/) inspired by [Andrew Marritt’s free online book, Bayesian Thinking for People Analytics](https://bayesian-thinking.andrewmarritt.ch/), which [I recommended here recently](https://blog-about-people-analytics.netlify.app/posts/2026-09-16-bayesian-thinking-for-people-analytics/).

[![Estimate attrition by department and compare job roles before and after partial pooling in the Bayesian income model.](./bayes-in-your-browser/bayes-in-your-browser-demo.gif)](https://lstehlik2809.github.io/bayes-in-your-browser/)

It uses the familiar [IBM attrition dataset](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset) and lets you estimate attrition proportions, compare income between groups, and fit linear and logistic regressions. It also includes ordinal regression for satisfaction ratings and a hierarchical income model that makes partial pooling across groups visible.

The first model runs as soon as you open the page. Try changing the prior or estimating attrition separately by department, then run it again and compare the posterior distributions and credible intervals. You can follow the sampling progress, and diagnostics help you spot when a fit needs more attention.

The calculations run in your browser. The site is plain HTML, CSS and JavaScript hosted on GitHub Pages, with a background worker handling the sampling so the interface stays responsive. There’s no model-fitting server to set up or pay for.

A couple of caveats: the IBM data are fictional, so this is a demonstration, not evidence about an actual workforce. And a friendly interface doesn’t remove the need to think about priors, model fit or what the data can and cannot tell us.

I find this a useful way to make some Bayesian tools available to people who wouldn’t otherwise run R or Python themselves. It also reminded me how much can happen inside a browser these days 🤓

Feel free to [give it a try here](https://lstehlik2809.github.io/bayes-in-your-browser/).

<!-- RELATED:BEGIN -->
## Related notes
- [[bayesian-simulation|Harnessing Bayesian analysis for business process simulation]]
- [[tabular-foundation-models-in-people-analytics|Tabular Foundation Models in People Analytics?]]
- [[bayesian-thinking-for-people-analytics|Bayesian Thinking for People Analytics]]
- [[bayesian-networks-in-people-analytics|Use of Bayesian networks in people analytics?]]
- [[job-comparator|A bet on a new job]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-10-27-bayes-in-your-browser/) on my blog.
