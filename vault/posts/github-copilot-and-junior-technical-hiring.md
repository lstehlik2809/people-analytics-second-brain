---
title: Impact of GitHub Copilot on junior technical hiring
description: About an interesting paper on how AI affects hiring for junior technical folks, using what I'd consider a pretty credible causal identification strategy.
date: '2026-11-29'
tags:
- ai-at-work
- generative-ai
- labor-economics
- causal-inference
- quasi-experiments
- recruitment-and-selection
original: https://blog-about-people-analytics.netlify.app/posts/2026-11-29-github-copilot-and-junior-technical-hiring/
---

Lindsey Raymond and Eleanor Wiske Dillon studied 5,414 multinationals. They used the date of each firm’s first scheduled GitHub contract review after Copilot’s enterprise launch as an instrument for adoption. Review dates were set before Copilot launched, and firms with earlier and later reviews had similar hiring trends beforehand. A year after a review, firms were about 20 percentage points more likely to have adopted Copilot than those still waiting for theirs.

A review could also affect hiring if it coincided with an annual budget reset, for example. To check for that possibility, the authors looked at reviews that took place before Copilot was available. They found no dip in technical hiring in the six months after those reviews.

And the results? For firms that adopted Copilot sooner because of their review, the authors estimate 29% fewer technical hires in the fourth quarter after the review. The 95% confidence interval is wide, ranging from 61% fewer hires to 9% more.

What caught my eye was where hiring slowed. The biggest declines were in junior roles that involved a lot of coding. Junior systems and infrastructure roles looked largely unaffected. You could miss that shift if you tracked only total technical headcount, which showed no clear change over the first year.

Full paper 👉 [https://arxiv.org/pdf/2611.31083](https://arxiv.org/pdf/2611.31083)

<figure>

![Two dot plots show estimates with 95% confidence intervals four quarters after contract review. Estimates for junior hiring are most negative in coding-heavy roles. The same pattern is absent among more experienced hires.](./github-copilot-and-junior-technical-hiring/rf_hiring_by_role_seniority_q4_levels_bars.png)
<figcaption><strong>Figure 8. Hiring effects by role and seniority</strong><br>
Roles are ordered by how much coding they involve. The estimates are for the fourth quarter after the scheduled reviews. I don’t see the same slowdown in coding-heavy roles among experienced hires on the right.<br>
Figure from Raymond &amp; Dillon (2026), <cite>AI-Assisted Programming and Labor Demand</cite>. <a href="https://arxiv.org/html/2611.31083v1/figures/rf_hiring_by_role_seniority_q4_levels_bars.png">Original PNG</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></figcaption>

</figure>

<!-- RELATED:BEGIN -->
## Related notes
- [[genai-and-disrupt-of-labor-market-signalling|Making talk cheap: How GenAI may disrupt labor-market signalling]]
- [[ai-and-collaboration-networks|What happens to collaboration when AI joins the team?]]
- [[ai-assistance-reduces-persistence|What happens to our own performance when the AI is suddenly gone?]]
- [[change-org-ai-outputs-vs-outcomes|Change.org: AI outputs vs outcomes]]
- [[hr-tech-ai-shift|How AI is reshaping HR-tech]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-11-29-github-copilot-and-junior-technical-hiring/) on my blog.
