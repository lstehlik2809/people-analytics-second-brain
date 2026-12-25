---
title: Improving a company career site with AI
description: How my own job search gave me an idea for improving a company's career site with AI.
date: '2023-05-04'
tags:
- recruitment-and-selection
- embeddings
- generative-ai
- web-apps
- career-development
original: https://blog-about-people-analytics.netlify.app/posts/2023-05-04-cv-job-match-career-site/
---

My recent exploration of new job opportunities has inspired me to consider what I would appreciate as a job candidate when visiting the career site of a company I'd like to work for. Specifically, I would appreciate the following flow:

1. Uploading my CV or simply pasting it into a text box.
2. Receiving a list of jobs sorted by the degree of match to my CV.
3. Seeing how my experience matches the requirements of a job I’m interested in and where there might be gaps.
4. Having the option to ask specific questions about the job (e.g. What could be the biggest challenge for me?)
5. Deciding whether to apply.

I think a process like this could make life easier for both job candidates and companies, especially when people are looking for jobs similar to those they’ve done in the past.

I tested the feasibility of this idea with 20 job ads from [One Model’s list of open roles in People Analytics](https://www.onemodel.co/roles-in-people-analytics-hr-technology) (by the way, kudos for that, One Model team 👏). Every two weeks, the updated demo checks that list and ranks the jobs it can match to a full posting on the employer’s career site. The rest appear below as links, without being compared to your CV.

You can try <a href="https://people-analytics-job-match.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">People Analytics Job Match</a> with your own CV or the sample CV. You can also paste in a job ad you’ve found elsewhere.

The initial matching uses embeddings and runs in your browser. If you’d like a closer look at a particular job, you can choose to share the two texts with OpenAI. The app then shows you which passages support each assessment. After all, if I haven’t mentioned SQL in my CV, it doesn’t necessarily mean I can’t use it.

<a href="https://people-analytics-job-match.ludek-stehlik.workers.dev/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">![People Analytics Job Match ranking US job openings for a fictional HRIS analyst, with a data governance role at Legend Biotech first.](./cv-job-match-career-site/screenshot.png)</a>

Let me know in the comments what you think about the flow and/or how you would improve it to make it even more useful for job candidates and companies.

<!-- RELATED:BEGIN -->
## Related notes
- [[employee-feedback-analysis-using-openai|Employee feedback analysis using tools from OpenAI]]
- [[searching-and-querying-aihr-blog-posts|Searching & querying AIHR blog posts on People Analytics topics]]
- [[hr-tech-ai-shift|How AI is reshaping HR-tech]]
- [[linkedin-contacts-job-positions|Analyzing LinkedIn connections' jobs using LLMs and the BERTopic package]]
- [[job-ai-exposure|How exposed are your job and other jobs to AI?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-05-04-cv-job-match-career-site/) on my blog.
