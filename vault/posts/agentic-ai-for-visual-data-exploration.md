---
title: Agentic AI for visual data exploration
description: For those who might be interested, I'm sharing an output from my experimentation with agentic AI frameworks like LangChain and LangGraph in the context of data insights democratization.
date: '2025-09-24'
tags:
- web-apps
- agentic-ai
- generative-ai
- organizational-culture
- employee-experience
- glassdoor
original: https://blog-about-people-analytics.netlify.app/posts/2025-09-24-agentic-ai-for-visual-data-exploration/
---

It’s a [simple agentic app](https://corporate-culture-explorer.ludek-stehlik.workers.dev/) for plain-language exploration of corporate culture data. Ask a question in everyday language, and a team of AI agents will plan the analysis, generate the visualization, and explain the findings.

**Give it a little time on the first run.** Your browser needs to download the Python libraries when you first click `Run analysis`. On a slower connection, the download alone can take a minute or more.

It runs on a public dataset from [*CultureX*](https://www.culturex.com/) with corporate culture scores across companies in different industries, measured through anonymous [*Glassdoor*](https://www.glassdoor.com) reviews between Jan 1, 2023, and Apr 4, 2025.
 
The current version uses several AI agents powered by Google’s Gemini models. Each handles a different step.

* **Clarifier** — asks up to 3 sharpening questions when your request is ambiguous (which companies, which metrics, what chart type, etc.); clear requests go straight to analysis
* **Planner** — designs the analysis strategy based on your request and the data
* **Critic** — reviews the plan and pushes back if something can be improved
* **Executor** — writes the Python code that runs in your browser to compute the statistics and generate the chart
* **Narrative** — summarizes the results of the calculations
* **Reviewer** — checks the chart against the code and the results and can ask for corrections
* **Explainer** — synthesizes everything into a concise insight for a non-technical audience

After the initial analysis, you can ask up to 5 follow-up questions. The AI uses a summary of earlier exchanges, including your answers to clarifying questions. Hit `New analysis` to start fresh.

<div style="text-align:center">

![](./agentic-ai-for-visual-data-exploration/app_pic.png)

</div>

It usually provides good outputs even with really simple plain language - but based on my experiments, it helps if you know what kind of dataviz and insights you want and spell that out for the agents 😉

[Happy exploring](https://corporate-culture-explorer.ludek-stehlik.workers.dev/) 🕵️‍♀️ And as usual, genAI can make mistakes, so don't trust the outputs blindly - always double-check 😉

----

P.S. You can still find the code for the original Streamlit version [here](https://github.com/lstehlik2809/AI-Dataviz-Exploration/tree/main).

<!-- RELATED:BEGIN -->
## Related notes
- [[ai-powered-data-exploration-assistant|Testing my GenAI skepticism]]
- [[people-analytics-that-comes-to-you|People Analytics that comes to you]]
- [[hr-tech-ai-shift|How AI is reshaping HR-tech]]
- [[employee-feedback-analysis-using-openai|Employee feedback analysis using tools from OpenAI]]
- [[directionally-correct-podcast-topic-explorer|Turning 165 Directionally Correct podcast episodes into an interactive topic explorer]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2025-09-24-agentic-ai-for-visual-data-exploration/) on my blog.
