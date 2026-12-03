---
title: Most HR dashboards shouldn't be built.
description: That's roughly where Andrew Marritt lands in his recent three-part series on dashboards in People Analytics, and he makes a convincing case.
date: '2026-12-03'
tags:
- people-analytics
- dashboards
- data-visualization
- workforce-planning
- bayesian-statistics
- web-apps
original: https://blog-about-people-analytics.netlify.app/posts/2026-12-03-most-hr-dashboards-shouldnt-be-built/
---

He also says [what a dashboard needs if you build one anyway](https://andrewmarritt.substack.com/p/what-to-do-when-you-have-to-build): a routine around it (a meeting, an owner and a defined response), control limits so people don't react to noise, forecasts shown only as a band, and a sentence on each chart saying what it shows. An LLM can write that sentence, but only if the numbers come from code, the uncertainty is stated, the text is labelled as machine-written, and you test whether it changes decisions.

I wanted to see what a dashboard built around these ideas would look like, so I built one 🤓

It's a staffing board for a contact centre, running on [NYC 311 call data](https://data.cityofnewyork.us/City-Government/311-Call-Center-Inquiry/wewp-mm3p) that's updated daily. Shift staffing is one of the few people-related uses where Andrew thinks [a live display can pay off](https://andrewmarritt.substack.com/p/dashboards-without-decisions): demand changes faster than the roster decision, and [a quiet board is a good outcome](https://andrewmarritt.substack.com/p/the-hidden-costs-of-dashboards).

What's on it:

- Four rules, each with a defined response, an owner and a deadline
- Each day judged against the range the model expected the day before
- The forecast drawn as a range, with no line to second-guess
- The peak-hour roster decision up front, followed by a chart showing agents spare or short for each of the next seven days
- Statements written by an LLM from numbers computed in code, with every number [checked by code before publishing](https://github.com/lstehlik2809/staffing-board-311), and each statement labelled and logged
- The same data shown the ordinary way (a tile with an arrow, a traffic light), next to what each would have flagged
- How often the board would have said "act" over the past months, replayed from forecasts that had no later data
- Statements that are machine-written, rule-based or switched off, plus three invented scenarios for running his read-judge-decide test with users

<figure class="l-body-outset">

![The 311 Staffing Board in Case B, with the roster recommendation and follow-up checks above charts for staffing and daily calls.](./most-hr-dashboards-shouldnt-be-built/board_screenshot.png)

</figure>

The Bayesian model behind it is [refitted in your browser](https://blog-about-people-analytics.netlify.app/posts/2026-10-27-bayes-in-your-browser/) in a few seconds, so you can check it matches the published forecast.

Check it out here 👉 [https://lstehlik2809.github.io/staffing-board-311/](https://lstehlik2809.github.io/staffing-board-311/)

⚠️ It's a demo. The routine, thresholds and staffing assumptions are mine, not NYC 311's, and the roster is a stand-in unless you enter your own.

If you work with shift-based teams, what would you change? And does anyone here routinely use control limits on their HR dashboards?

P.S. Thanks, Andrew, for writing (again) a great and very educative series. It can inspire many of us to change how we do our work and make it more impactful and meaningful 🙏

<!-- RELATED:BEGIN -->
## Related notes
- [[turnover-signal-and-noise|Nothing changed. The dashboard disagrees.]]
- [[xmr-charts-in-people-analytics|Do you use XmR charts for People Analytics use cases?]]
- [[change-detection|How to quickly navigate dashboard users to what they need to know?]]
- [[value-added-modeling|Goals saved above expected… for managers?]]
- [[decision-tree-foldback|What probability would change your mind about Sam?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-12-03-most-hr-dashboards-shouldnt-be-built/) on my blog.
