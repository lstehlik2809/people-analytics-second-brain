---
title: An interactive demo of Computerized Adaptive Testing
description: Sharing a byproduct of my recent efforts to learn Streamlit—an interactive demo that might be useful for anyone teaching psychometrics or simply curious about how modern psychometrics (relatively speaking 😉) works.
date: '2025-06-02'
tags:
- psychometrics
- bayesian-statistics
- teaching-tools
- web-apps
original: https://blog-about-people-analytics.netlify.app/posts/2025-06-02-cat-and-irt-demo/
---

Specifically, I decided to reimplement in [Streamlit](https://streamlit.io/)<sup><a href="#streamlit-note" aria-label="Read the note about the current version" data-router-ignore="true">*</a></sup> a [Computerized Adaptive Testing (CAT)](https://en.wikipedia.org/wiki/Computerized_adaptive_testing) and [Item Response Theory (IRT)](https://en.wikipedia.org/wiki/Item_response_theory) demo I originally built years ago in good old Excel.

The app illustrates the estimation of a psychological trait of [learning agility](https://psycnet.apa.org/buy/2022-19273-004) and showcases several key ideas behind CAT and IRT-based testing:

* **Item-level modeling** – how individuals respond to questions is modeled based on both the characteristics of each item (e.g. difficulty, discrimination) and the test-taker’s underlying trait or ability.
* **Continuous ability estimation** – the app updates the trait estimate in a Bayesian way after each response, rather than only at the end of the test.
* **Adaptive item selection** – items are chosen based on how informative they are given the test-taker’s current estimated trait level.
* **Efficiency and precision** – an adaptive test can reach a given level of precision with fewer items than a fixed test. In this demo, I let you go through all 24 items so you can see how the estimate and its uncertainty change along the way.

<a href="https://lstehlik2809.github.io/Computerized-Adaptive-Testing-Demo/" target="_blank" rel="noopener" data-router-ignore="true">![After eight responses, the estimated trait level is 0.99. Find probability shows a 42.1% posterior probability that θ is between 1 and 2. The graph shades this interval.](./cat-and-irt-demo/cat_irt_demo_app_screenshot.png)</a>

Try a little experiment. Choose the flat prior and click “Agree” on the first item (Q21). Which item do you get next? Now reset the test, choose the same prior and click “Disagree” instead. You should get Q15 the first time and Q3 the second. What happens if you switch to the normal prior? 😉

Here’s the <a href="https://lstehlik2809.github.io/Computerized-Adaptive-Testing-Demo/" target="_blank" rel="noopener" data-router-ignore="true">link to the app</a>. If you’re interested, you can copy the full code from [GitHub](https://github.com/lstehlik2809/Computerized-Adaptive-Testing-Demo.git) and customize the app to better suit your needs.

⚠️ Caveat: The app isn't intended as a valid and reliable measure of learning agility - it's purely for illustration purposes!

<small id="streamlit-note" style="scroll-margin-top: 6rem;">* As part of my effort to give the web apps on this blog a more consistent look and feel, I’ve since rewritten this demo in JavaScript. I now host it on GitHub Pages.</small>

<!-- RELATED:BEGIN -->
## Related notes
- [[passive-versus-active-information-acquisition|From passive to active information acquisition]]
- [[bayes-in-your-browser|Bayes in your browser]]
- [[detecting-personality-in-the-face-app|Reading personality from a face, now in your browser]]
- [[quantitative-intuition|What does the Chinese national football team have to do with People Analytics?]]
- [[openai-personality-interpretation|Ask your personality using GPT]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2025-06-02-cat-and-irt-demo/) on my blog.
