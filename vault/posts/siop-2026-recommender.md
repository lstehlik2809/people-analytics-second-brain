---
title: SIOP 2026 Recommender
description: How I used AI to plan my SIOP 2026 schedule, with screenshots of the now-retired app.
date: '2026-04-18'
tags:
- web-apps
- siop
- machine-learning
original: https://blog-about-people-analytics.netlify.app/posts/2026-04-18-siop-2026-recommender/
---

**Update** · I retired the SIOP 2026 Recommender after the conference. The app is no longer available, but you can still see how it worked in the four screenshots below.

Attending SIOP for the first time this year confronted me with something that more seasoned attendees are probably already used to and may even have a few tricks for handling.

I’m talking about the need to sift through a huge number of interesting sessions packed into 3–4 days of the conference and choose the ones that best match my interests and needs.

I’ll admit it freely: I was somewhat paralyzed by the sheer volume of options. The filtering options on the website did not help much either. Scrolling through everything was still endless and pretty mentally exhausting.

I needed help narrowing things down. As you can probably guess, AI came to the rescue 🤖 During our last Friday afternoon dedicated to exploration and experimentation, and over part of the weekend, I managed to build and deploy an app designed to help with exactly that.

How did it work?

* In the Profile section, you described what you wanted from the conference: your goals, keywords, what to avoid, and optionally your CV. You could also include skills you wanted to develop or acquire.
* You could adjust how strongly each of these inputs influenced the search.
* You got a ranked list of sessions, with schedule conflicts clearly marked.
* You got an optimized personal agenda that avoided overlapping sessions.
* As a bonus, you could explore an interactive SNA-style map of session similarity, with your top recommendations highlighted.

It made planning my first SIOP a lot easier 🤓

⚠️ As is often the case with AI, the recommendations were best treated as inspiration and checked against a reliable source such as the official SIOP schedule. The app worked only with session titles, not abstracts. Errors may have occurred during information extraction, and the embedding model didn’t capture every semantic nuance. So there was plenty of room for mistakes.

RIP, SIOP 2026 Recommender. You served us well 🫡 Thanks to everyone who tried it - it was fun building this.

Select any screenshot to open the full-size image in a new tab.

<figure style="margin:1.75rem 0;">

<figcaption style="font-size:1rem;line-height:1.5;margin:0 0 .6rem;"><strong>1. Profile</strong> · I told the app what I wanted to learn and which topics to avoid.</figcaption>

<a href="./siop-2026-recommender/page-01.png" data-router-ignore="true" target="_blank" rel="noopener" title="Open Profile at full size in a new tab">![A sample profile focused on auditing algorithmic hiring assessments for validity, fairness and adverse impact.](./siop-2026-recommender/page-01.png)</a>

</figure>

<figure style="margin:1.75rem 0;">

<figcaption style="font-size:1rem;line-height:1.5;margin:0 0 .6rem;"><strong>2. Recommendations</strong> · I could adjust the weights and see which sessions overlapped.</figcaption>

<a href="./siop-2026-recommender/page-02.png" data-router-ignore="true" target="_blank" rel="noopener" title="Open Recommendations at full size in a new tab">![Ranked sessions with relevance scores, dates, times and a column showing schedule conflicts.](./siop-2026-recommender/page-02.png)</a>

</figure>

<figure style="margin:1.75rem 0;">

<figcaption style="font-size:1rem;line-height:1.5;margin:0 0 .6rem;"><strong>3. My Agenda</strong> · The planner left time to get from one session to the next.</figcaption>

<a href="./siop-2026-recommender/page-03.png" data-router-ignore="true" target="_blank" rel="noopener" title="Open My Agenda at full size in a new tab">![A suggested Thursday agenda with a ten-minute travel buffer between sessions.](./siop-2026-recommender/page-03.png)</a>

</figure>

<figure style="margin:1.75rem 0;">

<figcaption style="font-size:1rem;line-height:1.5;margin:0 0 .6rem;"><strong>4. Explore Map</strong> · I could follow the links from a recommended session to others on similar topics.</figcaption>

<a href="./siop-2026-recommender/page-04.png" data-router-ignore="true" target="_blank" rel="noopener" title="Open Explore Map at full size in a new tab">![Network of conference sessions with recommendations highlighted in green and related sessions connected by lines.](./siop-2026-recommender/page-04.png)</a>

</figure>

<!-- RELATED:BEGIN -->
## Related notes
- [[siop-2026-reflection|SIOP through the wisdom of crowds: What I may have missed]]
- [[meeting-ego-network-app|Turning Outlook calendar data into a collaboration map]]
- [[cv-job-match-career-site|Improving a company career site with AI]]
- [[searching-and-querying-aihr-blog-posts|Searching & querying AIHR blog posts on People Analytics topics]]
- [[directionally-correct-podcast-topic-explorer|Turning 165 Directionally Correct podcast episodes into an interactive topic explorer]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-04-18-siop-2026-recommender/) on my blog.
