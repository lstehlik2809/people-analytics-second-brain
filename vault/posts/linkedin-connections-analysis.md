---
title: Exploring your LinkedIn connections
description: An introduction to a simple web app for analysing LinkedIn connections.
date: '2021-12-16'
tags:
- web-apps
- linkedin
- collaboration
- network-analysis
original: https://blog-about-people-analytics.netlify.app/posts/2021-12-16-linkedin-connections-analysis/
---

If you like to use the end of the year as an opportunity for deeper self-reflection, you might enjoy <a href="https://lstehlik2809.github.io/linkedin-connections-analysis/" target="_blank" rel="noopener" data-router-ignore="true">this simple app</a> I have put together over the past weekend.

Once you open your LinkedIn connections data in the app (you can easily download the data by following the instructions in the app or in [this video](https://www.youtube.com/watch?v=FLWSmiBxQQY)), it automatically generates basic descriptive statistics about your LinkedIn connections:

* Cumulative number of connections over time
* Number of established connections by years, months, and days of the week
* Top N companies by the number of established connections
* Top N positions by their frequency among your connections (based on whole position titles, bigrams and single words)
* Proportion of connections by their gender (based on your connections' first name)

<a href="https://lstehlik2809.github.io/linkedin-connections-analysis/" target="_blank" rel="noopener" data-router-ignore="true">![Switching from years to months and weekdays, exploring companies and comparing job titles, word pairs and individual words.](./linkedin-connections-analysis/linkedin-connections.gif)</a>

Unfortunately, since there is no information about your connections' connections in the data, the app cannot perform more advanced SNA-type of analyses on it. Still, I think you may find some of the statistics useful, or at least interesting and entertaining.

You can take it as a kind of Christmas gift for my fellow LinkedIn users. Enjoy exploring your connections! And if you'd like to explore and better manage also your company's internal collaboration networks, then check out what we do at [Time is Ltd.](https://www.timeisltd.com/)

P.S. The app runs in your browser and your data stays on your device. If you don’t want to use your own data, you can explore the fictitious sample data already loaded in the app.

P.P.S. Big thanks to [Sebastian Vorac](https://www.linkedin.com/in/sebastian-vor%C3%A1%C4%8D-93361526/) for bringing me to this idea and for UX review. Any remaining errors are, of course, mine alone.

<!-- RELATED:BEGIN -->
## Related notes
- [[linkedin-contacts-job-positions|Analyzing LinkedIn connections' jobs using LLMs and the BERTopic package]]
- [[directionally-correct-podcast-topic-explorer|Turning 152 Directionally Correct podcast episodes into an interactive topic explorer]]
- [[searching-and-querying-aihr-blog-posts|Searching & querying AIHR blog posts on People Analytics topics]]
- [[agentic-ai-for-visual-data-exploration|Agentic AI for visual data exploration]]
- [[people-graph-query-demo|Querying a people graph: where graphs add value]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2021-12-16-linkedin-connections-analysis/) on my blog.
