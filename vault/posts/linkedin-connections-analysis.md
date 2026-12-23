---
title: Exploring your LinkedIn connections
description: When did you add the most people to your LinkedIn network? Which companies and job titles turn up most often? A little app to help you find out.
date: '2021-12-16'
tags:
- web-apps
- linkedin
- network-analysis
- data-visualization
original: https://blog-about-people-analytics.netlify.app/posts/2021-12-16-linkedin-connections-analysis/
---

If you like to use the end of the year as an opportunity for a bit of self-reflection, you might enjoy <a href="https://lstehlik2809.github.io/linkedin-connections-analysis/" target="_blank" rel="noopener" data-router-ignore="true">this little app</a> I put together one weekend.

Do you remember which year you made the most new connections on LinkedIn? Try guessing before you look. And if there’s a peak in a particular year, can you recall what you were doing differently back then?

<a href="https://lstehlik2809.github.io/linkedin-connections-analysis/" target="_blank" rel="noopener" data-router-ignore="true">![The sample network grows to 2,400 connections. The biggest increase was in 2024, with 474 new connections.](./linkedin-connections-analysis/network-growth.png)</a>

The app opens with 2,400 fictitious connections, so you can play with it straight away. To try it on your own data, follow the instructions under <strong>How to get your data</strong>, unzip the archive you get from LinkedIn and open <strong>Connections.csv</strong> in the app. Your file stays on your device.

You can also look at the months and days of the week when you made the most connections and see which companies your contacts work for.

<a href="https://lstehlik2809.github.io/linkedin-connections-analysis/" target="_blank" rel="noopener" data-router-ignore="true">![Switching from years to months and weekdays, exploring companies and comparing job titles, word pairs and individual words.](./linkedin-connections-analysis/linkedin-connections.gif)</a>

What I find particularly interesting is how much the picture changes when you split job titles into pairs of consecutive words. In the sample data, for instance, 242 people have the job title “People Analytics Manager”. But the words “people analytics” appear 510 times. Who are the others? Try typing “people analytics” into the Position filter in the table.

<a href="https://lstehlik2809.github.io/linkedin-connections-analysis/" target="_blank" rel="noopener" data-router-ignore="true">![The most frequent word pairs in the sample job titles include people analytics, business partner and HR business.](./linkedin-connections-analysis/job-titles.png)</a>

There’s also a rough estimate of the gender breakdown, both overall and by year. I’d take it with a grain of salt. It’s based on first names and a US and UK reference list. Some names are missing from the list, and even when there’s a match, it can be wrong.

Unfortunately, the file doesn’t tell you which of your connections are connected to one another. So if you were hoping to do some more advanced social network analysis, you’re out of luck. The file also leaves out people you’re no longer connected to.

You can take the app as a little Christmas gift for my fellow LinkedIn users. Enjoy exploring your connections!

P.S. Big thanks to <a href="https://www.linkedin.com/in/sebastian-vor%C3%A1%C4%8D-93361526/" target="_blank" rel="noopener">Sebastian Vorac</a> for giving me the idea and reviewing the user experience. Any remaining errors are, of course, mine alone.

<!-- RELATED:BEGIN -->
## Related notes
- [[linkedin-contacts-job-positions|Analyzing LinkedIn connections' jobs using LLMs and the BERTopic package]]
- [[david-green-hr-people-sna-network|Mapping the People Analytics universe]]
- [[people-graph-query-demo|Querying a people graph: where graphs add value]]
- [[directionally-correct-podcast-topic-explorer|Turning 152 Directionally Correct podcast episodes into an interactive topic explorer]]
- [[searching-and-querying-aihr-blog-posts|Searching & querying AIHR blog posts on People Analytics topics]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2021-12-16-linkedin-connections-analysis/) on my blog.
