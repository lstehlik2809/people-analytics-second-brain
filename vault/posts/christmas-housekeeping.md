---
title: A bit of Christmas housekeeping on my People Analytics blog
description: If you’ve bookmarked any of the apps I’ve shared here over the years, you may want to check whether they’re still where you left them.
date: '2026-12-31'
tags:
- web-apps
- people-analytics-practice
- knowledge-management
- generative-ai
original: https://blog-about-people-analytics.netlify.app/posts/2026-12-31-christmas-housekeeping/
---

In December 2021, I put together a little app for analyzing LinkedIn connections. Towards the end of [the post introducing the app](https://blog-about-people-analytics.netlify.app/posts/2021-12-16-linkedin-connections-analysis/), I suggested that my fellow LinkedIn users could take it as a kind of Christmas gift.

It somehow didn’t occur to me at the time that I’d be spending part of my Christmas holidays five years later servicing the gift 😉

LinkedIn’s timing was impeccable. [On December 20](https://www.linkedin.com/help/linkedin/answer/a1339364/download-your-account-data), a few days before I updated the app, LinkedIn stopped including your connections’ current employers and job titles in the data you can download.

So if you’d like to know which companies employ most of your LinkedIn connections, I hope you’ve kept an older copy of `Connections.csv`.

You can still use a recent download to see, for instance, how many of your current connections you made in a given year. And if you’re just curious to see what the [app](https://lstehlik2809.github.io/linkedin-connections-analysis/) does, I’ve provided you with 2,400 fictitious connections to play with. See the [update to the original post](https://blog-about-people-analytics.netlify.app/posts/2021-12-16-linkedin-connections-analysis/#update-december-2026) for details.

The LinkedIn app was one of several I’d built in R Shiny and hosted on shinyapps.io. When I learned that Posit was [moving shinyapps.io to Connect Cloud](https://docs.posit.co/shinyapps.io/guide/migration/), I thought I might as well revisit the others. Over Christmas, I finally had some time for this and a few other things I hadn’t got around to during the year.

I ended up going through my Streamlit apps as well. In a few cases, I had to replace the original LLMs as they were no longer available.

Most of the apps are now on GitHub Pages, which makes it much easier for me to maintain them and update the underlying data. I also gave them a bit of a facelift. And with the help of AI, it took surprisingly little time to get some of the additional features I had in mind to work reasonably well.

For instance, some three years ago, I put together a little search engine for AIHR blog posts. Let’s say I use it to find a few case studies describing what different companies did to reduce employee turnover. My next question would probably be “How many of these companies actually checked whether the measures they took had any effect on turnover?”

In the updated [People Analytics Explorer](https://people-analytics-explorer.ludek-stehlik.workers.dev/), you can select up to four articles and ask just that. I’d also suggest clicking on the references to see whether you and the LLM agree on what constitutes evidence of an effect 😉

While updating the links in the original posts, I also had a closer look at the topics I’d assigned to them.

Would you have looked for my post on [comparing job offers](https://lstehlik2809.github.io/job-comparator/) under “decision making” or “decision analysis”? Apparently, I couldn’t make up my mind either, as I’d assigned it to both 🙃

I managed to reduce the number of topics from 111 to 78. Since each of them is also a node in the knowledge graph of my [second People Analytics brain](https://lstehlik2809.github.io/people-analytics-second-brain/), you’ll see the changes there as well.

If you usually get here via a link to a particular post, you may have missed the changes to the [home page](https://blog-about-people-analytics.netlify.app/). I’ve arranged the posts in tiles, which will hopefully make it a bit easier to browse through them. If you’re looking for the posts accompanying the apps listed below, click on [web apps](https://blog-about-people-analytics.netlify.app/#category:web_apps).

<figure>

<a href="https://blog-about-people-analytics.netlify.app/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">![The new home page with a grid of posts and a list of topics to filter them by.](./christmas-housekeeping/home-page.png)</a>

</figure>

## Where have the apps moved to?

Here are the new links in case you’d like to update your bookmarks. There were 17 apps on shinyapps.io and Streamlit. There are 16 links below because I’ve combined the two employee turnover dashboards into one.

**Employee turnover, pay and employee feedback**

* [Employee turnover dashboard](https://lstehlik2809.github.io/Turnover-Analytics-Dashboard/)
* [What predicts voluntary employee turnover?](https://lstehlik2809.github.io/voluntary-turnover-predictors/)
* [Gender pay gap explorer](https://lstehlik2809.github.io/gender-pay-gap-analysis/)
* [Exploring topics in employee feedback](https://lstehlik2809.github.io/Employee-Feedback-Analysis-Using-OpenAI/)

**Looking for a job and deciding which offer to accept**

* [Exploring your LinkedIn connections](https://lstehlik2809.github.io/linkedin-connections-analysis/)
* [Matching your CV to People Analytics jobs](https://people-analytics-job-match.ludek-stehlik.workers.dev/)
* [Comparing job offers](https://lstehlik2809.github.io/job-comparator/)

**Personality and psychometrics**

* [Ask Your Personality](https://ask-your-personality.ludek-stehlik.workers.dev/)
* [Mapping personality profiles in 3D](https://lstehlik2809.github.io/personality-mapping/)
* [How computerized adaptive testing works](https://lstehlik2809.github.io/Computerized-Adaptive-Testing-Demo/)

**Culture**

* [Hofstede’s cultural dimensions](https://lstehlik2809.github.io/hofstede-cultural-dimensions/)
* [Cultural Traveler](https://lstehlik2809.github.io/cultural-traveler/)
* [Corporate Culture Explorer](https://corporate-culture-explorer.ludek-stehlik.workers.dev/)

**HRM research and practice**

* [Evidence-Based HRM Knowledge Test](https://lstehlik2809.github.io/evidence-based-hrm-test/)
* [Deloitte’s Global Human Capital Trends, 2011–2023](https://lstehlik2809.github.io/deloitte-hc-trends/)
* [People Analytics Explorer (AIHR articles)](https://people-analytics-explorer.ludek-stehlik.workers.dev/)

## What about the other apps?

I’ve also updated the following apps, all of which you’ll find at their original URLs. You can now, for instance, play with Face Reader without having to make faces at your webcam 😉

* **Turnover, staffing and managerial decisions** — [Signal or noise in employee turnover?](https://lstehlik2809.github.io/turnover-signal-noise/), [311 Staffing Board](https://lstehlik2809.github.io/staffing-board-311/), [Manager Effect Lab](https://lstehlik2809.github.io/manager-effect-lab/), [Manager Agent](https://manageragent.org/), [Foldback](https://lstehlik2809.github.io/foldback/)
* **Statistics and machine learning** — [Simulating the Dunning–Kruger effect](https://lstehlik2809.github.io/Dunning-Kruger-Effect-Statistical-Artifact/index.html), [Bayes in Your Browser](https://lstehlik2809.github.io/bayes-in-your-browser/), [People Analytics Model Lab](https://lstehlik2809.github.io/people-analytics-model-lab/), [Why do so many car accidents happen close to home?](https://lstehlik2809.github.io/Car-Travel-Simulator/)
* **Networks** — [Your meeting network](https://lstehlik2809.github.io/calendar-ego-network-app/), [Who appears in David Green’s newsletter?](https://lstehlik2809.github.io/david-green-hr-people-network/), [People Graph Query Demo](https://lstehlik2809.github.io/people-graph-query-demo/)
* **Personality and facial expressions** — [Personality profiles and life success](https://lstehlik2809.github.io/life-success-profile-match/), [Faces and the Big Five](https://lstehlik2809.github.io/estimating-personality-from-a-facial-photo-app/), [Face Reader](https://lstehlik2809.github.io/face-emotion-reader/)
* **Research, conferences and podcasts** — [HR Causal Evidence Map](https://lstehlik2809.github.io/hr-evidence-atlas/), [SIOP 2026 sessions](https://lstehlik2809.github.io/siop-2026-reflection/), [Directionally Correct podcast topic explorer](https://lstehlik2809.github.io/directionally-correct-topic-map/), [Working from home and national culture](https://lstehlik2809.github.io/hofstede-wfh/), [Work & AI](https://lstehlik2809.github.io/work-and-ai/)

P.S. One of the posts ended up with an app it didn’t have before. If you’ve read *The Laws of Thought* and would like to explore who influenced whom, who collaborated with whom and who disagreed with whom, you may find this little [interactive map](https://lstehlik2809.github.io/the-laws-of-thought/) useful.

<!-- RELATED:BEGIN -->
## Related notes
- [[searching-and-querying-aihr-blog-posts|Searching & querying AIHR blog posts on People Analytics topics]]
- [[linkedin-connections-analysis|Exploring your LinkedIn connections]]
- [[how-well-did-my-posts-age|Which of my blog posts aged like wine and which like milk?]]
- [[directionally-correct-podcast-topic-explorer|Turning 165 Directionally Correct podcast episodes into an interactive topic explorer]]
- [[linkedin-contacts-job-positions|Analyzing LinkedIn connections' jobs using LLMs and the BERTopic package]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-12-31-christmas-housekeeping/) on my blog.
