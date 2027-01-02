---
title: Which of my blog posts aged like wine and which like milk?
description: A little year-end audit of three years of People Analytics blogging. Five posts I’d happily share again and three I’d edit first.
date: '2026-12-31'
tags:
- people-analytics-practice
- critical-thinking
- evidence-based-management
- research-methods
- recruitment-and-selection
- ai-at-work
original: https://blog-about-people-analytics.netlify.app/posts/2026-12-31-how-well-did-my-posts-age/
---

In February 2025, I wrote a post about how different analytical choices can lead to quite different conclusions, even when analyzing the very same data. I ended it by wondering whether sensitivity analysis should be a standard part of our analytical practice.

About ten months later, I managed to provide a nice illustration of why it should be. Unfortunately, at my own expense 🙃

With the end of the year approaching, I got curious about which of the things I’d written here over the past three years I’d still be comfortable sharing today, given what we’ve learned in the meantime. So I put my [second People Analytics brain](https://lstehlik2809.github.io/people-analytics-second-brain/) to a slightly less pleasant use than usual and went looking for some examples among the 159 posts from 2024–2026.

The original idea was to put together two Top 5 lists. I ended up with five and three. Before you draw any conclusions about my success rate, please bear in mind who did the selection 😉 Also, quite a few of the posts are along the lines of “Look what I managed to do in R over the weekend.” It’s a bit difficult for subsequent research to prove me wrong on those.

<figure>

![Two bottles from the 2024 vintage. A fly seems to prefer the milk to the wine.](./how-well-did-my-posts-age/vintage-2024.jpg)

</figure>

## The wine

**Would you still bother writing a nice cover letter?**

When [writing a proposal tailored to a particular job](https://blog-about-people-analytics.netlify.app/posts/2025-11-06-genai-and-disrupt-of-labor-market-signalling/) became ridiculously cheap, I wondered what employers would use instead to tell applicants apart. I ended the post suggesting they might want to look for “alternative, new (or perhaps old 😉) signals.”

I’m particularly pleased with the “perhaps old” bit. In a recent [working paper](https://arxiv.org/abs/2612.38607), Arjun Ramani and Whitney Zhang looked at hiring practices in nearly 10,000 US firms. For entry-level jobs in occupations with few signals that are hard to fake with AI, employers relied more on referrals, recruiters, experience and formal qualifications, and put applicants through more intensive interviews.

Btw, if you’re a fresh graduate, how do you like the idea of your previous work experience becoming more important in getting you your first job?

**One more predictor of employee turnover**

One thing I’d noticed in several datasets was that you could [predict something about people’s likelihood of leaving](https://blog-about-people-analytics.netlify.app/posts/2024-08-29-survey-participation-and-attrition-prediction/) before you’d even seen their responses to an engagement survey. It helped to know whether they’d filled it out at all.

In a [study of physicians and advanced practitioners](https://pmc.ncbi.nlm.nih.gov/articles/PMC12533773/), advanced practitioners who skipped a well-being survey were almost 10 times as likely to leave in the following quarter as those who responded. Before you rush to put this number in a slide deck, the 95% CI for the relative risk was **[1.22, 76.65]** 😅 The pattern also varied by profession and by how long after the survey the researchers checked.

Which, translated into SQL, means I’d be quite particular about which of the two tables (survey invitations vs. survey responses) goes on the left-hand side of my `LEFT JOIN` 😉

**Good manager or lucky team?**

I quite liked [the idea of repeatedly assigning managers to different teams at random](https://blog-about-people-analytics.netlify.app/posts/2025-06-12-causal-impact-of-leadership-skills/) and checking whose teams consistently did better than you’d expect given the individual skills of their members.

What I’d obviously want to know before going through the logistical nightmare of organizing such an assessment is how much doing well on a bunch of group puzzles tells me about managing people at work.

The [published version of the first paper](https://doi.org/10.1093/qje/qjag004) I wrote about has some encouraging data on this. The better performers in the lab got promoted more often in real life (admittedly, a rather small sample of 73 people). And in a separate study, some of the skills predictive of managerial performance in the lab also predicted sales in the stores the managers ran.

Btw, in the original experiment, people who volunteered to manage a team did worse, on average, than those appointed by lottery. Any volunteers for the assessment? 😉

**Same data, same research question…**

In [my February post](https://blog-about-people-analytics.netlify.app/posts/2025-02-02-analytical-choices-and-variability/), 29 teams of analysts were trying to figure out whether football referees were more likely to give red cards to players with darker skin. Depending on whom you’d asked, you’d have got an estimated odds ratio anywhere between 0.89 and 2.93.

How typical was that particular example? In a [paper published in *Nature* in 2026](https://www.nature.com/articles/s41586-025-09844-9) covering 504 reanalyses of 100 studies, 74% of the reanalyses led to the same conclusion as the original study, 24% found no effect or were inconclusive and 2% suggested an effect in the opposite direction.

Only 34% came within 0.05 of the original estimate on the Cohen’s *d* scale.

If I’m trying to figure out whether a retention program will pay for itself, I’d be very happy to hear that all the analysts agree it reduces turnover. I’d still like to know whether we’re talking about two fewer resignations or twenty.

**A second career for collaboration metadata**

Having worked at Time is Ltd., I’m probably a bit biased here. I was quite pleased to see [some of the “boring” data on meetings, emails, chats, etc.](https://blog-about-people-analytics.netlify.app/posts/2025-12-02-hr-tech-ai-shift/) finding another use in assessing the impact of GenAI at work.

A nice example is [this preprint](https://arxiv.org/abs/2610.32461) tracking the rollout of Microsoft Copilot over 13 months in a business unit with 12,040 employees. People who started using Copilot regularly initiated more collaboration and, on average, reached about three additional colleagues per month in the first few months. At the same time, they relied relatively more on colleagues they’d already collaborated with a lot.

If I save half an hour preparing an analysis with AI and then ask two of my colleagues to spend 15 minutes each checking it for me, how much time have *we* saved? I’d love to know how often something like this happens. Unfortunately, the meeting and chat logs won’t tell us what those colleagues were asked to do.

## And the milk?

**Which correction for publication bias would you like?**

Back to [my December post on nudging](https://blog-about-people-analytics.netlify.app/posts/2025-12-15-nudge-effectiveness/). Here’s the sentence I’d most like to edit.

> However, after correcting for publication bias (see the corresponding funnel plot below), the pooled effect is statistically indistinguishable from zero.

As [Ulrich Schimmack pointed out](https://replicationindex.com/2026/09/09/assessing-nudge-impact-a-comprehensive-second-order-monster-analysis/) in his post-publication review of [the paper](https://doi.org/10.1002/bdm.70053), quite a bit depends on how you go about doing the correcting. With PET-PEESE, you get a Cohen’s *d* of practically zero. With robust Bayesian meta-analysis, you get *d* = 0.29, 95% CI [0.15, 0.43]. The unadjusted estimate was 0.27.

Had I added “using PET-PEESE” and reported the other estimate alongside it, I suspect I’d have had a much harder time writing the rest of the post.

I’m still struggling a bit with what I’d do with an average effect of nudging across such different interventions and contexts. I’m much less comfortable with my rather categorical statement that we can’t tell which nudges work.

**How difficult is it to fake a personality test?**

If I asked you to rate how conscientious you are when applying for a job, you’d probably have a pretty good idea of where on the scale to put the check mark. What if I asked you to choose between two equally desirable statements, only one of which tapped into conscientiousness?

[My post on forced-choice personality questionnaires](https://blog-about-people-analytics.netlify.app/posts/2024-01-11-personality-assessments-and-faking/) was fairly optimistic about the benefits of the latter approach in selection settings. I’d now be a bit more specific about which traits, which questionnaires and, increasingly, *who’s filling them out*.

In [a recent study](https://doi.org/10.1111/ijsa.70075) with 219 accounting and finance professionals, the advantage depended on the trait being assessed. Neither of the two forced-choice formats showed a clear improvement in criterion-related validity. And two of the three GenAI models the authors put through the same exercise managed to outfake the humans across all three formats.

One question I’d add to my list for the test vendor today is how well their questionnaire works when the candidate has a little help.

**What’s behind the job candidate?**

I suggested that [standardizing backgrounds in video interviews](https://blog-about-people-analytics.netlify.app/posts/2024-02-15-video-interviews-and-biases/) should be considered best practice. In one of the experiments I’d read about, applicants who happened to support the same political party as the assessor got better interview ratings.

One fairly obvious question I failed to ask was how often you can actually tell from somebody’s living room which party they vote for.

In [two subsequent studies](https://doi.org/10.1080/1359432X.2025.2517592), one with 626 mock interviewees and the other with 523 actual applicants to competitive educational programs, background cues revealing personal or protected characteristics were very rare and unrelated to the ratings in these prerecorded interviews.

I’d probably move “standardize the background” a good few places down my list of things to worry about when designing a selection procedure.

----

P.S. It’s just occurred to me that, strictly speaking, the post on nudging didn’t age badly. All those estimates were already in the paper in December 2025. The milk was sour when I put it in the fridge 🙃

If you remember a post of mine that deserves one of the two remaining spots on the second list, please do let me know. Preferably with a link to the study that would make me change my mind. And, just to be on the safe side, the page number as well 😉

<!-- RELATED:BEGIN -->
## Related notes
- [[christmas-housekeeping|A bit of Christmas housekeeping on my People Analytics blog]]
- [[expected-remaining-time|Does your team belong among “light bulbs” or “wines”?]]
- [[ai-agent-personality-pairing|I asked AI if a paper was solid. Then I asked it to run the numbers.]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
- [[quantitative-intuition|What does the Chinese national football team have to do with People Analytics?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-12-31-how-well-did-my-posts-age/) on my blog.
