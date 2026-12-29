---
title: Ask your personality using GPT
description: Can Generative AI like GPT meaningfully interpret personality profiles?
date: '2023-04-11'
tags:
- personality
- hogan-assessments
- generative-ai
- psychometrics
- web-apps
original: https://blog-about-people-analytics.netlify.app/posts/2023-04-11-openai-personality-interpretation/
---

One of my friends recently asked me if I could provide him with an interpretation of a free personality test he took on the internet. As a joke, I asked him if he had already tried using GPT for this.

This sparked my interest in how GPT would actually handle this kind of task. So, I provided it with my Hogan Personality Inventory (HPI) profile (in percentile scores, as requested), and to my surprise, it performed quite well - even when asked about more complex questions like interactions between my scores on selected scales or my strengths and weaknesses for specific jobs and tasks.

Based on this experience, I created a simple POC app where users can input their HPI profile and some contextual information, such as their current or desired job, and ask GPT predefined or their own questions about their personality.

Link to the app: <a href="https://ask-your-personality.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Ask Your Personality</a> <em>(see update below)</em>

![](./openai-personality-interpretation/appScreenshot.png)

I've only tested it on a few profiles, so if you know your HPI profile (or your Big Five traits that are behind HPI), I would be happy to hear how you perceive the face validity and potential usefulness of the generated interpretations. Perhaps I have just become a victim of the well-known Barnum effect 😉

I am well aware that there are clear risks associated with using a generic GPT for such a task. However, I believe that with proper fine-tuning, an explicit disclaimer, and access to a qualified professional for possible consultation, it could be a useful tool for helping people gain self-awareness more easily - in many situations a crucial prerequisite for high-quality decisions. What do you think?

---

## Update (December 2026)

More than three years after writing this post, I thought I’d give it another try.

I was curious to see how a more capable model (GPT-6.2 Sol with reasoning effort set to medium) would do if I also gave it a few pointers on how to interpret the scores.

The app now supports all three Hogan personality assessments (HPI, HDS, and MVPI), including their subscales. You can use them individually or in combination. If you don’t feel like typing in all the scores, you can paste them in or upload a PDF or a screenshot. Just check that the app read them correctly before asking your first question.

All the original caveats still apply, including the one about the Barnum effect. 😉

<a href="https://ask-your-personality.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Try the updated app</a>

<a href="https://ask-your-personality.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">![Ask Your Personality showing an illustrative answer for a fictional profile, with the scores behind each observation and a field for a follow-up question.](./openai-personality-interpretation/ask-your-personality-reader.png)</a>

<!-- RELATED:BEGIN -->
## Related notes
- [[detecting-personality-in-the-face-app|Reading personality from a face, now in your browser]]
- [[ai-agent-personality-pairing|I asked AI if a paper was solid. Then I asked it to run the numbers.]]
- [[detecting-personality-in-the-face|Can a simple algorithm read your personality from your face?]]
- [[employee-feedback-analysis-using-openai|Employee feedback analysis using tools from OpenAI]]
- [[chatgpt-and-employee-feedback|Using ChatGPT to summarize and explore employee feedback?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-04-11-openai-personality-interpretation/) on my blog.
