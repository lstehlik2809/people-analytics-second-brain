---
title: A bet on a new job
description: Sharing a by-product of my search for a new full-time job.
date: '2023-06-28'
tags:
- web-apps
- career-development
- bayesian-statistics
- simulation
- decision-making
- decision-analysis
original: https://blog-about-people-analytics.netlify.app/posts/2023-06-28-job-comparator/
---

Being in the final phase of my new job search, I wanted to be able to aggregate the information and impressions I gathered during the hiring process, with all the uncertainties, to make the best decision possible.

To do this, I put together a “back-of-the-envelope” calculation that combines, in a Bayesian way, the impressions one has of various aspects of the jobs one is applying for.  

<a href="https://lstehlik2809.github.io/job-comparator/" target="_blank" rel="noopener" data-router-ignore="true">![Example comparison of three job offers. The median satisfaction scores are 72.1 for product analyst, 63.5 for data scientist and 58.2 for consultant.](./job-comparator/dashboard.png)</a>

It works with several factors that research suggests are related to job satisfaction and that a person has the chance to estimate subjectively to some degree during the hiring process from job ads, interviews, sample tasks, company reviews from current or former employees on Glassdoor, etc. Specifically, it takes into account the following factors:

* Compensation
* Job security
* Work-life balance
* Career progression
* Organizational culture
* Job content
* Benefits
* Relationships with supervisors
* Relationships with colleagues

One's task is to simply determine, based on the available information, the range of how much he or she can expect to be satisfied with these factors in a given job. The app then aggregates the evidence and estimates the expected overall level of job satisfaction, including a level of uncertainty that can provide a guide as to where the person should try to obtain some additional information to reduce this uncertainty. It starts from the same neutral assumption about each factor and updates it with the given range. The narrower the range, the stronger the update. One can also adjust the weights of each factor based on one's personal preferences.

For example, how much can you really tell about work-life balance from a job ad saying the company offers flexible working hours? I’d probably opt for a pretty wide range. Asking a few prospective colleagues when they last had to work over the weekend might help me narrow it down.

In the example above, I gave work-life balance and job content the highest weights. Try changing the weights and rerunning the comparison to see what happens to the three job offers.

If you have at least two job offers to choose from, you may find the app as useful as I did. Here’s a <a href="https://lstehlik2809.github.io/job-comparator/" target="_blank" rel="noopener" data-router-ignore="true">link to the app</a>.

<!-- RELATED:BEGIN -->
## Related notes
- [[decision-tree-foldback|What probability would change your mind about Sam?]]
- [[bayes-in-your-browser|Bayes in your browser]]
- [[cv-job-match-career-site|Improving a company career site with AI]]
- [[bayesian-simulation|Harnessing Bayesian analysis for business process simulation]]
- [[overview-of-predictors-of-voluntary-employee-turnover|Overview of predictors of voluntary employee turnover]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-06-28-job-comparator/) on my blog.
