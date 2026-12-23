---
title: Ask your personality using GPT
description: Can Generative AI like GPT meaningfully interpret personality profiles?
date: '2023-04-11'
tags:
- web-apps
- generative-ai
- ai
- personality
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

## Update — December 2026

More than three years after publishing this post, I decided to revisit the little experiment described above.

I was curious to see what would happen if, in addition to using a more capable model, I gave it some specific guidance on how to interpret the assessment results.

The app now supports all three Hogan personality assessments (HPI, HDS, and MVPI), including their subscales. You can use them individually or in combination. Enter the scores you have, paste them in, or upload a PDF or screenshot and check what the AI has read before you ask your first question.

I’ve incorporated a set of interpretation guidelines based on my experience and training in the Hogan Development Survey. For the MVPI subscales, I’ve also drawn on Hogan’s published subscale guide.

What I’m particularly curious about is how well the app handles some of the more interesting combinations of scores. What would you make, for example, of someone who scores high on Ambition but low on Recognition? And what, if anything, do the subscales add to the interpretation?

All the original caveats still apply, including the one about the Barnum effect. 😉

<a href="https://ask-your-personality.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Try the updated app</a>

<a href="https://ask-your-personality.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">![Ask Your Personality with a fictional profile and the Adjustment subscales expanded.](./openai-personality-interpretation/ask-your-personality-2026.png)</a>

<!-- RELATED:BEGIN -->
## Related notes
- [[detecting-personality-in-the-face-app|Reading personality from a face, now in your browser]]
- [[detecting-personality-in-the-face|Can a simple algorithm read your personality from your face?]]
- [[ai-agent-personality-pairing|I asked AI if a paper was solid. Then I asked it to run the numbers.]]
- [[employee-feedback-analysis-using-openai|Employee feedback analysis using tools from OpenAI]]
- [[chatgpt-and-employee-feedback|Using ChatGPT to summarize and explore employee feedback?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-04-11-openai-personality-interpretation/) on my blog.
