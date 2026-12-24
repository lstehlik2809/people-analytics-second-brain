---
title: Searching & querying AIHR blog posts on People Analytics topics
description: I'm sharing a by-product of my learning about vector database search that may be useful to some of you who want to learn something new about People Analytics.
date: '2023-07-11'
tags:
- web-apps
- people-analytics-practice
- embeddings
- learning-and-development
original: https://blog-about-people-analytics.netlify.app/posts/2023-07-11-searching-and-querying-aihr-blog-posts/
---

It’s an app that allows you to quickly search for People Analytics topics in a database of almost 260 [AIHR blog posts](https://www.aihr.com/blog/) and get key ideas and insights from the posts that best match your search topic, with the possibility to go to the original post via a provided link.

![](./searching-and-querying-aihr-blog-posts/plot.png)

The cluster analysis revealed that the posts cover more than 30 topics, so there's a lot to choose from. Feel free to give it a try and let me know how it works for you. Here's a <a href="https://people-analytics-explorer.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">link to the app</a> <em>(see the update below)</em>.

Last but not least, a big "thank you" goes to AIHR and all the contributing authors for putting together such an amazing resource on People Analytics 🙏

---

## Update (December 2026)

A little over three years after writing this post, I got back to playing around with the app.

One of the things I wanted to be able to do was to pick an article or two from the search results, do another search, add an article I came across there and then ask a question about all of them.

You can now do this in the updated version of the app, which I’ve called <a href="https://people-analytics-explorer.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">People Analytics Explorer</a>. Click on <strong>Select</strong> next to the articles you’re interested in (up to four) and then on <strong>Ask about selection</strong>. You can also pick articles from the topic map or from the ones you’ve saved for later.

You can ask your own questions or use one of the suggestions to get a summary, compare the articles or see how you might put some of the ideas into practice.

Incidentally, if the app can’t answer your question, it doesn’t necessarily mean that the answer isn’t in any of the articles. GPT-6.1 Terra works with brief notes on each of the 184 articles currently in the database, so the bit you’re interested in may simply have been left out. Click on any of the numbered references to see the notes and follow the link to the original article.

If you give it a try, I’d be curious to hear how it works for you.

<a href="https://people-analytics-explorer.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">![People Analytics Explorer homepage with the search field, Ask AI button and a preview of the topic map.](./searching-and-querying-aihr-blog-posts/people-analytics-explorer.png)</a>

<!-- RELATED:BEGIN -->
## Related notes
- [[directionally-correct-podcast-topic-explorer|Turning 152 Directionally Correct podcast episodes into an interactive topic explorer]]
- [[people-analytics-second-brain|My second People Analytics brain - both for people and AI agents]]
- [[employee-feedback-analysis-using-openai|Employee feedback analysis using tools from OpenAI]]
- [[people-analytics-news-feed|A daily AI briefer for People Analytics]]
- [[linkedin-contacts-job-positions|Analyzing LinkedIn connections' jobs using LLMs and the BERTopic package]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-07-11-searching-and-querying-aihr-blog-posts/) on my blog.
