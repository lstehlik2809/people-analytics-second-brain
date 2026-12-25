---
title: I asked AI if a paper was solid. Then I asked it to run the numbers.
description: A human–AI personality study, 29,925 ratings, and a one-off experiment in handing the follow-up to an agent.
date: '2026-12-10'
tags:
- agentic-ai
- generative-ai
- human-ai-interaction
- personality
- big-five
- bayesian-statistics
- research-methods
original: https://blog-about-people-analytics.netlify.app/posts/2026-12-10-ai-agent-personality-pairing/
---

> **An experiment, with a grain of salt.** This post was produced end to end by AI, including the reanalysis, code, charts, writing, and publication. I set the direction and added a few instructions along the way, but **the work has not undergone a thorough human review**. Checks by other AI agents do not replace that. Please treat the analysis and conclusions as provisional.

“Is this solid?” That was my entire question. I’d pasted a link to a paper by Harang Ju and Sinan Aral about what happens when you give an AI teammate a personality. One result caught my eye. People who scored higher on extraversion seemed to get a worse deal when their AI teammate was prompted to be conscientious. Should an extravert think twice before asking their bot to be organized and thorough?

About a minute later, ChatGPT pointed out a wrinkle that made me wonder. If one person makes five ads with the same bot and several people rate each ad, how many independent chances have we had to learn whether that bot suits that person? The authors had shared their data and Python code. So I asked the agent to *try it*. Then another thought occurred to me: this could make an interesting blog post. Why not ask it to make the charts, write up what happened, and publish the whole thing too?

So that’s the experiment you’re reading. I gave ChatGPT Pro the question, a suggested model, the audience and permission to publish. I asked for reproducible code and other agents to review it. The agent chose the exact model and checks, ran them and drafted this post in my voice. **This is a one-off test of how far I could take a follow-up question with that little steering. I do not plan to make it my default way of writing blog posts.**

## How many people made those ads?

Ju and Aral gave 1,258 people 40 minutes each to make ads for a real think tank with a GPT-4o teammate. The people filled out a ten-item Big Five questionnaire. The bot got a randomly assigned high or low instruction for each of the five traits. That gives you 32 possible prompt combinations. A separate group rated the resulting ads, and the researchers even ran a subset on X, reaching nearly five million impressions. That last bit is one reason the paper was worth a look. Someone went to the trouble of finding out whether people would actually click. <a href="https://doi.org/10.1073/pnas.2530627123" target="_blank" rel="noopener">Paper</a> · <a href="https://arxiv.org/html/2511.13979v4" target="_blank" rel="noopener">Open full text</a>

For the reanalysis I was interested in one outcome, the human-rated quality of the ads. The published code averages three scores from 1 to 7 for the text, the image and how likely the rater thinks they’d be to click. Then it rounds the average. Those are judgments about ads. The X campaign measured actual clicks, and I left that part of the study alone. After applying the authors’ complete-trait rule, the agent counted **29,925 ratings of 7,219 ads made by 1,215 people**, with 1,168 raters doing the scoring. The median creator contributed five ads. One contributed 78. Imagine how much say that last person could have about what works for people with their personality. <a href="https://osf.io/qr5ae/" target="_blank" rel="noopener">Data</a> · <a href="https://github.com/harangju/personality-pairing/blob/5031eea6ddb4aa5dc070a7e6b06c86b8bba82c23/replicate.py" target="_blank" rel="noopener">Authors’ analysis code</a>

## First, change just one thing

The agent refit the authors’ ordinal regression and recovered the three coefficients featured in the paper to within 0.003. Then it kept the data, model and coefficients exactly the same and changed how it calculated the standard errors. Ratings of work from the same creator could now move together. That matters because the creator received the randomized prompt assignment once, however prolific they turned out to be.

<figure>

![The three featured interaction estimates stay in the same place. Their 95% confidence intervals widen when ratings are clustered by creator. Five of 25 comparisons passed the original false-discovery threshold and none pass after clustering.](./ai-agent-personality-pairing/creator-intervals.png)

</figure>

Take the extraversion result. For a person one standard deviation higher on extraversion, the estimated odds ratio for a higher rating with the high versus low conscientiousness prompt was about **13% smaller**. With creator clustering, the pointwise interval still runs from about 21% smaller to 4% smaller. So why does the chart say zero of 25? Because you get 25 chances to find an interesting pairing when you cross five human traits with five bot instructions. Using the authors’ Benjamini–Hochberg correction across those 25 tests, five passed the 5% threshold in the original fit. With creator clustering, even the smallest adjusted p-value was 0.125. The estimate for extraversion stayed put. What changed was how confidently I’d pick it out of the grid.

## What if we let all 25 pairings inform one another?

The chat had also suggested a hierarchical Bayesian model. Here that means giving each creator, ad and rater their own baseline. Some people make better ads across the board. Some raters are generous with their sevens. The model also learns how much the 25 pairing effects tend to vary. If most look small, it takes more evidence for any one of them to stand out. It’s a consequential assumption. A genuinely unusual pairing can get pulled too far toward its neighbors.

<figure>

![Posterior estimates for all 25 combinations of a human trait and a prompt trait cluster near zero. Every 95% credible interval spans zero, including the three combinations emphasized in the paper.](./ai-agent-personality-pairing/pooled-interactions.png)

</figure>

Here’s what the model expects on a scale I find easier to picture. Take two otherwise average profiles a standard deviation apart in extraversion. For each, ask how switching the conscientiousness prompt from low to high changes the chance that a rater gives an ad a rounded score of **at least 5 out of 7**. The estimated difference between those two changes was **−0.02 percentage points**, with a 95% credible interval from **−0.65 to +0.34 points**. That calculation averages equally over the 16 combinations of the other four prompt instructions and accounts for variation among creators, ads and raters. It’s a model estimate for this task and these submitted ads. It says very little about whether my writing assistant should push back more often.

How much of that near-zero estimate comes from pooling? Quite a bit. The agent refit the same model with a separate, more permissive prior for each pairing. For extraversion and the conscientiousness prompt, the estimate moved to **−1.09 percentage points** and the interval widened to **−2.76 to +0.61**. One of the 25 individual intervals now fell entirely on one side of zero, for human conscientiousness paired with an openness prompt. That wasn't one of the three combinations in the abstract. I’d take the difference between these fits seriously. The data give me little confidence in a specific matching rule, and the model has a say in how close to zero the estimates look.

There’s a measurement question here too. Each human trait gets just two questionnaire items. On the AI side, the authors checked whether changing the prompt changed things like elaboration in a first message or how often the bot asked permission. The standardized differences on their language measures were 0.12–0.17. The researchers themselves use “personality” as shorthand for prompted behavior. I’d want to see a matching rule beat a good common prompt with a fresh group of people before using someone’s personality score to assign an AI teammate. That would be a fun test in its own right.

## What did the agents actually check?

I used **ChatGPT Pro with GPT-6 Pro** for this experiment. From my side it was one conversation. Behind it, the lead agent could read the spreadsheet, follow the shared chat to the paper, download the OSF release, run Python, render a Distill post and push it to GitHub. I didn’t choose the priors, specify the chart axes or copy numbers from a notebook into a draft. The review agents inherited the same model. They got different jobs.

One rebuilt the rating sample from the CSVs and checked the category calculation row by row. Another fitted the original regression independently in statsmodels and checked the standard errors. Its extra check allowed observations to be related through *either* the creator *or* the rater. Again, none of the 25 comparisons passed the 5% threshold. A third checked the story against the paper, the supplement and the dated preregistration. It caught an easy mistake. A label in the replication script makes it sound as though only same-trait pairings were predicted in advance. The preregistration actually names some cross-trait pairings involving human openness. The three combinations featured in the abstract fall outside those named predictions. Other agents handled the figures and the site build. <a href="https://osf.io/jfzha/" target="_blank" rel="noopener">Preregistration</a> · <a href="https://arxiv.org/src/2511.13979v4" target="_blank" rel="noopener">Supplement, Table S39 (v4 source archive)</a>

The first read of the paper took roughly a minute. The whole workflow took **roughly two hours end to end**, including the reanalysis, checks, writing, figures, publication, and a delay getting the files onto the site. That is a rough account of this particular experiment, not a benchmark. It also assumes the connections and site infrastructure were already set up. The time spent checking the data, rereading the preregistration, and making the result reproducible counted just as much as the model fitting.

The part I’d like to keep from this experiment is what happened to that first question. I could go from “I wonder how much that matters” to a number I can inspect, with the original estimate sitting right next to it. Credit to Ju and Aral for making that possible. As for my next blog post, I still like writing those myself 🙂

<a href="https://github.com/lstehlik2809/People_Analytics_Blog/tree/master/scripts/ai-personality-pairing-reanalysis" target="_blank" rel="noopener">Run the analysis and remake both charts</a>. The directory includes the locked Python environment, the complete table of 25 comparisons, the priors and the sampling and predictive checks.


<details>
<summary>An additional implementation, sensitivity checks, and downloadable code</summary>

A separately implemented robustness analysis also reproduced the original coefficients, modeled shared creators, ads, and raters, and compared shared interaction shrinkage with independent interaction priors. It reached the same qualitative conclusion for the three highlighted pairings, while retaining the exploratory positive conscientiousness × AI-openness result under independent priors. It also checked the consequences of giving each creator equal weight.

The two implementations use different priors and report different practical contrasts, so their numerical results should not be mixed. Some baseline parameters in the original fits mixed slowly: the maximum reported R-hat was about 1.016 for the primary fit and 1.035 across all three fits. The interaction estimates mixed better. The additional implementation extended its main sampling run and reached a maximum R-hat of 1.0088, with no divergences. These diagnostics concern computation, not whether the modeling assumptions are true.

Read the <a href="https://blog-about-people-analytics.netlify.app/posts/2026-12-10-ai-agent-personality-pairing/reanalysis/analysis/technical-supplement.html" target="_blank" rel="noopener">additional technical supplement</a>, inspect its <a href="https://github.com/lstehlik2809/People_Analytics_Blog/tree/master/_posts/2026-12-10-ai-agent-personality-pairing/reanalysis" target="_blank" rel="noopener">code and aggregate outputs</a>, or <a href="https://blog-about-people-analytics.netlify.app/posts/2026-12-10-ai-agent-personality-pairing/personality-pairing-reanalysis.zip" target="_blank" rel="noopener">download the reproducibility package</a>. The package retrieves and verifies the original OSF archive rather than redistributing participant-level data. The supplement distinguishes this additional model, all priors, diagnostics, uncertainty intervals, and the remaining limitations.

</details>

<!-- RELATED:BEGIN -->
## Related notes
- [[probability-words-humans-vs-ai|Probability words: humans vs. AI]]
- [[openai-personality-interpretation|Ask your personality using GPT]]
- [[ai-powered-data-exploration-assistant|Testing my GenAI skepticism]]
- [[ai-assistance-reduces-persistence|What happens to our own performance when the AI is suddenly gone?]]
- [[ai-suggestibility|Loftus & Palmer 2.0: Replicating human bias in AI]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-12-10-ai-agent-personality-pairing/) on my blog.
