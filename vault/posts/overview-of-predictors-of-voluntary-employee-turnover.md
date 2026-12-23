---
title: Overview of predictors of voluntary employee turnover
description: An interactive app for comparing 57 predictors of voluntary employee turnover across 316 studies.
date: '2021-12-12'
tags:
- web-apps
- employee-turnover
- meta-analysis
- data-visualization
original: https://blog-about-people-analytics.netlify.app/posts/2021-12-12-overview-of-predictors-of-voluntary-employee-turnover/
---

```r
knitr::opts_chunk$set(echo = FALSE)
```

Although the 'Great Resignation' in some parts of the world may be due in no small part to factors specific to the COVID-19 pandemic, it is still useful in this context to draw on the extensive research on employee turnover carried out in the run-up to the pandemic.

A useful overview of such findings is provided, for example, by a 2017 meta-analysis by Rubenstein et al. that summarizes the significance of 57 predictors of voluntary turnover from 9 different domains based on 316 studies from 1975 to 2016 involving more than 300,000 people.
To make it easier to assimilate these findings, I extracted them from the original article and visualized them in a simple interactive app that helps one to quickly explore and grasp the estimated magnitude, direction, and reliability of the effect of each factor, along with information on the degree of their actionability. The last feature is based purely on my own judgement, so please take it with a grain of salt, or adjust it in your mind using your own judgement. I originally built the app in R Shiny. It now runs directly in your browser. Try it out and let me know if you find it useful.

➡️ https://lstehlik2809.github.io/voluntary-turnover-predictors/

[![Overview of predictors of voluntary employee turnover](./overview-of-predictors-of-voluntary-employee-turnover/turnover_predictors_app.png)](https://lstehlik2809.github.io/voluntary-turnover-predictors/)

And here is the original research paper on which the interactive app is based.

<object data="./overview-of-predictors-of-voluntary-employee-turnover/Rubenstein_et_al-2017-Personnel_Psychology.pdf" type="application/pdf" height="400px">
    <embed src="./overview-of-predictors-of-voluntary-employee-turnover/Rubenstein_et_al-2017-Personnel_Psychology.pdf">
        <p>This browser does not support PDFs. Please download the PDF to view it: <a href="./overview-of-predictors-of-voluntary-employee-turnover/Rubenstein_et_al-2017-Personnel_Psychology.pdf">Download PDF</a>.</p>
    </embed>
</object>

<!-- RELATED:BEGIN -->
## Related notes
- [[survey-participation-and-attrition-prediction|People may signal their exit intentions not only by their actions but also by their inactions]]
- [[resources-on-retention-and-downsizing|Some resources on staff retention and downsizing]]
- [[predictors-of-stay-intentions-vs-actual-resignations|Talk vs. Walk: Predictors of staying intentions vs. actual quitting behavior]]
- [[turnover-signal-and-noise|Nothing changed. The dashboard disagrees.]]
- [[contagious-turnover|Is contagious turnover overrated? Probably only if you ignore the managers.]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2021-12-12-overview-of-predictors-of-voluntary-employee-turnover/) on my blog.
