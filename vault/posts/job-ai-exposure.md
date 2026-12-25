---
title: How exposed are your job and other jobs to AI?
description: I built a small app to explore that using data from the U.S. Bureau of Labor Statistics and O*NET.
date: '2026-09-18'
tags:
- web-apps
- ai
- future-of-work
- skills
- labor-economics
- data-visualization
- ai-at-work
original: https://blog-about-people-analytics.netlify.app/posts/2026-09-18-job-ai-exposure/
---

As part of a recent training on using AI effectively, I created Work & AI - a [small app](https://lstehlik2809.github.io/work-and-ai/) for anyone curious about how AI might affect our jobs.

It combines AI exposure categories and 2025–2035 employment projections from the U.S. Bureau of Labor Statistics with job descriptions, tasks and skills from O*NET.

You can look up a job title, select skills you use, or describe what you actually do. Then explore questions like:

* How exposed is this occupation to AI, and is employment expected to grow or shrink?
* In which occupational families and occupations with similar skill requirements is AI exposure concentrated?
* Which skills are relatively more/less common in occupations with higher or lower AI exposure?

Try comparing HR specialists with payroll and timekeeping clerks. Both are in the “very high” AI exposure category. Between 2025 and 2035, employment is projected to grow by 6.4% for the former and shrink by 15.9% for the latter.

You can open that comparison with one click or use “Take a tour” to have a look around.

<figure style="text-align:center;">

  <a href="https://lstehlik2809.github.io/work-and-ai/" target="_blank" rel="noopener">![HR specialists and payroll clerks both have very high AI exposure. Projected employment change for 2025–2035 is +6.4% and −15.9%, respectively.](./job-ai-exposure/app_pic2.png)</a>

</figure>

Just a few things that caught my eye so far:

* In occupations least exposed to AI, the most disproportionately represented skills overlap pretty nicely with what programmers are often said to do these days when working with AI agents: operations control and monitoring, quality control, and troubleshooting 😅
* Software developers sit in the “very high” AI exposure category, yet employment is projected to grow by 10.2% between 2025 and 2035. High exposure and growing demand can coexist 😯 (The supplementary descriptive stats also suggested that higher AI exposure does not line up with a simple pattern of lower employment growth - median projected growth is 1.9% in Low-exposure occupations, 3.35% in both Moderate and High, and 2.7% in Very high - see chart below.)
* Within several occupational families - e.g., healthcare practitioners or personal care and service - the picture varies quite a bit, with occupations more or less evenly spread across all four AI exposure levels 🤔

<figure style="text-align:center;">

  ![Projected growth varies widely across 831 U.S. occupations. Median growth is 1.9% for low AI exposure, 3.35% for moderate and high, and 2.7% for very high.](./job-ai-exposure/chart.png)
  <figcaption>Each point is one BLS occupation. Boxes show the middle half of occupations; diamonds mark empirical medians. The dashed line marks zero projected growth. Differences between growth percentages are percentage points (pp).</figcaption>

</figure>

⚠️ Several things to keep in mind: Exposure can mean AI helping with the work as well as doing parts of it, so it doesn’t measure replacement probability. These are U.S. occupational estimates that might not generalize well to other parts of the world. Also, things are moving pretty quickly, so what was true - even just roughly - last year or this year may no longer be true next year.

If you want to play with it, go [here](https://lstehlik2809.github.io/work-and-ai/).

<!-- RELATED:BEGIN -->
## Related notes
- [[hr-tech-ai-shift|How AI is reshaping HR-tech]]
- [[cv-job-match-career-site|Improving a company career site with AI]]
- [[linkedin-contacts-job-positions|Analyzing LinkedIn connections' jobs using LLMs and the BERTopic package]]
- [[ai-at-work-worker-preferences|AI implementation at work: worker preferences for task changes]]
- [[searching-and-querying-aihr-blog-posts|Searching & querying AIHR blog posts on People Analytics topics]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-09-18-job-ai-exposure/) on my blog.
