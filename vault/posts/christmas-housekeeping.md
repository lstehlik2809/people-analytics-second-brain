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

In December 2021, I put together a little app for analyzing LinkedIn connections. Towards the end of <a href="https://blog-about-people-analytics.netlify.app/posts/2021-12-16-linkedin-connections-analysis/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">the post introducing the app</a>, I suggested that my fellow LinkedIn users could take it as a kind of Christmas gift.

It somehow didn’t occur to me at the time that I’d be spending part of my Christmas holidays five years later servicing the gift 😉

LinkedIn’s timing was impeccable. <a href="https://www.linkedin.com/help/linkedin/answer/a1339364/download-your-account-data" target="_blank" rel="noopener noreferrer" data-router-ignore="true">On December 20</a>, a few days before I updated the app, LinkedIn stopped including your connections’ current employers and job titles in the data you can download.

So if you’d like to know which companies employ most of your LinkedIn connections, I hope you’ve kept an older copy of `Connections.csv`.

You can still use a recent download to see, for instance, how many of your current connections you made in a given year. And if you’re just curious to see what the <a href="https://lstehlik2809.github.io/linkedin-connections-analysis/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">app</a> does, I’ve provided you with 2,400 fictitious connections to play with. See the <a href="https://blog-about-people-analytics.netlify.app/posts/2021-12-16-linkedin-connections-analysis/#update-december-2026" target="_blank" rel="noopener noreferrer" data-router-ignore="true">update to the original post</a> for details.

The LinkedIn app was one of several I’d built in R Shiny and hosted on shinyapps.io. When I learned that Posit was <a href="https://docs.posit.co/shinyapps.io/guide/migration/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">moving shinyapps.io to Connect Cloud</a>, I thought I might as well revisit the others. Over Christmas, I finally had some time for this and a few other things I hadn’t got around to during the year.

I ended up going through my Streamlit apps as well. In a few cases, I had to replace the original LLMs as they were no longer available.

Most of the apps are now on GitHub Pages, which makes it much easier for me to maintain them and update the underlying data. I also gave them a bit of a facelift. And with the help of AI, it took surprisingly little time to get some of the additional features I had in mind to work reasonably well.

For instance, some three years ago, I put together a little search engine for AIHR blog posts. Let’s say I use it to find a few case studies describing what different companies did to reduce employee turnover. My next question would probably be “How many of these companies actually checked whether the measures they took had any effect on turnover?”

In the updated <a href="https://people-analytics-explorer.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">People Analytics Explorer</a>, you can select up to four articles and ask just that. I’d also suggest clicking on the references to see whether you and the LLM agree on what constitutes evidence of an effect 😉

While updating the links in the original posts, I also had a closer look at the topics I’d assigned to them.

Would you have looked for my post on <a href="https://lstehlik2809.github.io/job-comparator/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">comparing job offers</a> under “decision making” or “decision analysis”? Apparently, I couldn’t make up my mind either, as I’d assigned it to both 🙃

I managed to reduce the number of topics from 111 to 78. Since each of them is also a node in the knowledge graph of my <a href="https://lstehlik2809.github.io/people-analytics-second-brain/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">second People Analytics brain</a>, you’ll see the changes there as well.

If you usually get here via a link to a particular post, you may have missed the changes to the <a href="https://blog-about-people-analytics.netlify.app/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">home page</a>. I’ve arranged the posts in tiles, which will hopefully make it a bit easier to browse through them. If you’re looking for the posts accompanying the apps listed below, click on <a href="https://blog-about-people-analytics.netlify.app/#category:web_apps" target="_blank" rel="noopener noreferrer" data-router-ignore="true">web apps</a>.

<figure>

<a href="https://blog-about-people-analytics.netlify.app/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">![The new home page with a grid of posts and a list of topics to filter them by.](./christmas-housekeeping/home-page.png)</a>

</figure>

## Where have the apps moved to?

Here are the new links in case you’d like to update your bookmarks. There were 17 apps on shinyapps.io and Streamlit. There are 16 links below because I’ve combined the two employee turnover dashboards into one.

**Employee turnover, pay and employee feedback**

* <a href="https://lstehlik2809.github.io/Turnover-Analytics-Dashboard/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Employee turnover dashboard</a>
* <a href="https://lstehlik2809.github.io/voluntary-turnover-predictors/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">What predicts voluntary employee turnover?</a>
* <a href="https://lstehlik2809.github.io/gender-pay-gap-analysis/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Gender pay gap explorer</a>
* <a href="https://lstehlik2809.github.io/Employee-Feedback-Analysis-Using-OpenAI/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Exploring topics in employee feedback</a>

**Looking for a job and deciding which offer to accept**

* <a href="https://lstehlik2809.github.io/linkedin-connections-analysis/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Exploring your LinkedIn connections</a>
* <a href="https://people-analytics-job-match.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Matching your CV to People Analytics jobs</a>
* <a href="https://lstehlik2809.github.io/job-comparator/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Comparing job offers</a>

**Personality and psychometrics**

* <a href="https://ask-your-personality.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Ask Your Personality</a>
* <a href="https://lstehlik2809.github.io/personality-mapping/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Mapping personality profiles in 3D</a>
* <a href="https://lstehlik2809.github.io/Computerized-Adaptive-Testing-Demo/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">How computerized adaptive testing works</a>

**Culture**

* <a href="https://lstehlik2809.github.io/hofstede-cultural-dimensions/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Hofstede’s cultural dimensions</a>
* <a href="https://lstehlik2809.github.io/cultural-traveler/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Cultural Traveler</a>
* <a href="https://corporate-culture-explorer.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Corporate Culture Explorer</a>

**HRM research and practice**

* <a href="https://lstehlik2809.github.io/evidence-based-hrm-test/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Evidence-Based HRM Knowledge Test</a>
* <a href="https://lstehlik2809.github.io/deloitte-hc-trends/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Deloitte’s Global Human Capital Trends, 2011–2023</a>
* <a href="https://people-analytics-explorer.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">People Analytics Explorer (AIHR articles)</a>

## What about the other apps?

I’ve also updated the following apps, all of which you’ll find at their original URLs. You can now, for instance, play with Face Reader without having to make faces at your webcam 😉

* **Turnover, staffing and managerial decisions** — <a href="https://lstehlik2809.github.io/turnover-signal-noise/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Signal or noise in employee turnover?</a>, <a href="https://lstehlik2809.github.io/staffing-board-311/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">311 Staffing Board</a>, <a href="https://lstehlik2809.github.io/manager-effect-lab/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Manager Effect Lab</a>, <a href="https://manageragent.org/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Manager Agent</a>, <a href="https://lstehlik2809.github.io/foldback/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Foldback</a>
* **Statistics and machine learning** — <a href="https://lstehlik2809.github.io/Dunning-Kruger-Effect-Statistical-Artifact/index.html" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Simulating the Dunning–Kruger effect</a>, <a href="https://lstehlik2809.github.io/bayes-in-your-browser/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Bayes in Your Browser</a>, <a href="https://lstehlik2809.github.io/people-analytics-model-lab/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">People Analytics Model Lab</a>, <a href="https://lstehlik2809.github.io/Car-Travel-Simulator/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Why do so many car accidents happen close to home?</a>
* **Networks** — <a href="https://lstehlik2809.github.io/calendar-ego-network-app/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Your meeting network</a>, <a href="https://lstehlik2809.github.io/david-green-hr-people-network/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Who appears in David Green’s newsletter?</a>, <a href="https://lstehlik2809.github.io/people-graph-query-demo/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">People Graph Query Demo</a>
* **Personality and facial expressions** — <a href="https://lstehlik2809.github.io/life-success-profile-match/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Personality profiles and life success</a>, <a href="https://lstehlik2809.github.io/estimating-personality-from-a-facial-photo-app/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Faces and the Big Five</a>, <a href="https://lstehlik2809.github.io/face-emotion-reader/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Face Reader</a>
* **Research, conferences and podcasts** — <a href="https://lstehlik2809.github.io/hr-evidence-atlas/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">HR Causal Evidence Map</a>, <a href="https://lstehlik2809.github.io/siop-2026-reflection/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">SIOP 2026 sessions</a>, <a href="https://lstehlik2809.github.io/directionally-correct-topic-map/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Directionally Correct podcast topic explorer</a>, <a href="https://lstehlik2809.github.io/hofstede-wfh/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Working from home and national culture</a>, <a href="https://lstehlik2809.github.io/work-and-ai/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Work &amp; AI</a>

P.S. One of the posts ended up with an app it didn’t have before. If you’ve read *The Laws of Thought* and would like to explore who influenced whom, who collaborated with whom and who disagreed with whom, you may find this little <a href="https://lstehlik2809.github.io/the-laws-of-thought/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">interactive map</a> useful.

<!-- RELATED:BEGIN -->
## Related notes
- [[searching-and-querying-aihr-blog-posts|Searching & querying AIHR blog posts on People Analytics topics]]
- [[linkedin-connections-analysis|Exploring your LinkedIn connections]]
- [[how-well-did-my-posts-age|Which of my blog posts aged like wine and which like milk?]]
- [[directionally-correct-podcast-topic-explorer|Turning 165 Directionally Correct podcast episodes into an interactive topic explorer]]
- [[people-analytics-second-brain|My second People Analytics brain - both for people and AI agents]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-12-31-christmas-housekeeping/) on my blog.
