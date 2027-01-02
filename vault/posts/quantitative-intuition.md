---
title: What does the Chinese national football team have to do with People Analytics?
description: I was wondering if I could get 58% more people to score above 70 on a data literacy test without teaching anybody a thing.
date: '2027-01-02'
tags:
- fun-with-data
- statistics
- learning-and-development
- psychometrics
- generative-ai
original: https://blog-about-people-analytics.netlify.app/posts/2027-01-02-quantitative-intuition/
---

What would help the Chinese men’s national football team more? Doubling the population of China or making the average Chinese person a slightly better football player? 🤔

<figure>

![A scout looks through binoculars at a lone footballer juggling a ball far to the right of a bell curve formed by players in red shirts.](./quantitative-intuition/one-in-a-billion.png)
<figcaption>Illustration generated with AI.</figcaption>

</figure>

I can’t say I’d given this question much thought until I recently stumbled upon Jacob Falkovich’s blog, <a href="https://putanumonit.com/2020/01/01/welcome/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Putanumonit</a>, and his post “<a href="https://putanumonit.com/2015/11/10/003-soccer1/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Tails of Great Soccer Players</a>”.

Jacob moved the average by a full standard deviation. Out of curiosity, I tried something a bit closer to “slightly” 🙂

Let’s assume, as Jacob did, that football skills are normally distributed. Set the bar at six standard deviations above the mean and you’d expect roughly one person in a billion to clear it. Double the population and you’d expect twice as many. Shift the mean by 0.2 standard deviations instead, leaving the SD unchanged, and you’d expect about 3.4 times as many. I guess I’d go with the football lessons then.

How well a normal distribution approximates football skills that far out in the tail is, of course, another question. But reading this post and another one of Jacob’s, “<a href="https://putanumonit.com/2016/03/09/019_bell-shifts/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">For Whom the Bell Shifts?</a>”, got me wondering how much of a difference the very same 0.2 SD would make in a somewhat less competitive environment, e.g., a company-wide data literacy test 🤓

Imagine your colleagues from L&D sharing with you the good news that, following their data literacy program, **58% more employees scored above 70** on the test.

I guess one of my first questions would be, “And how many scored below 30?”

Let’s assume, for the sake of simplicity, that the same 10,000 employees took the test before and after the program, with normally distributed scores on both occasions. Initially, the mean was 50 and the SD 10.

Increase the mean by 0.2 SD, i.e., from 50 to 52, leaving the SD at 10, and you’d expect the number of employees scoring above 70 to go up from some 228 to 359. That’s your 58% increase. Or, if you prefer, an increase from 2.3% to 3.6% of everybody who took the test. I can see why L&D would go with the 58% 😉

Now, I can get the very same 58% increase by leaving the mean at 50 and increasing the SD from 10 to roughly 11.11. Say those who were already quite good with data got even better, while some of the others did worse.

And the number of employees scoring below 30?

<figure>

<a href="./quantitative-intuition/two-tails.png" target="_blank" rel="noopener noreferrer" data-router-ignore="true">![Expected counts out of 10,000. Both scenarios give 359 scores above 70, up from 228. Below 30, the count falls from 228 to 139 with a higher mean and rises to 359 with a wider spread.](./quantitative-intuition/two-tails.png)</a>

</figure>

In the first case, the expected number of employees scoring below 30 drops from 228 to 139. In the second one, it also goes up by 58%, from 228 to 359.

Incidentally, I could get the latter result without anybody’s data literacy changing one bit. I could make the second test less reliable. Mind you, if the reliability of the scores was .80 to start with, it would have to drop to about .65 in this example.

How come?

Say you’d have scored 69 and I’d have scored 71. Two extra points would get you over the bar. Two points off my score would put me below it.

The thing is, there are more of you than there are of me 🙂

With our bell curve, I’d expect about 132 people to score between 68 and 70 and only 88 between 70 and 72. So, even if the <a href="https://github.com/lstehlik2809/quantitative-intuition/blob/main/quantitative-intuition/references/models.md#how-much-noise-would-it-take" target="_blank" rel="noopener noreferrer" data-router-ignore="true">extra measurement error</a> is just as likely to cost you a few points as it is to give you a few extra ones, I’d expect more people to cross the 70-point mark on their way up than on their way down.

Unfortunately for my colleagues from L&D, the very same logic applies at the other end of the distribution. At 30, I’d expect more people to cross the line on their way down 🤓

Suppose the whole idea behind the program was to help those struggling with the very basics. And let’s say you actually counted 228 employees scoring below 30 before the program and 139 afterwards. How many of the 139 were among the original 228?

For all we know, it could be all 139 or none of them. I’d have to match the two sets of test scores to tell you.

And how many of the original 228 would have done better the second time around even without the program, simply because they’d had a bad day the first time? 🙂

Back to football. Say we now win by at least three goals twice as often as we used to. I’d quite like ChatGPT to ask me, “And how often do you lose by three or more?”

So, with a bit of help from ChatGPT itself, I put together a skill called <a href="https://github.com/lstehlik2809/quantitative-intuition" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Quantitative Intuition</a>. One of the things I ask it to do is to come up with different explanations for the same number and suggest what else to look at to tell them apart.

Here’s my rather free translation of a few more of the <a href="https://github.com/lstehlik2809/quantitative-intuition/blob/main/quantitative-intuition/references/heuristics.md" target="_blank" rel="noopener noreferrer" data-router-ignore="true">35 heuristics</a> I ended up with 🙂

- You say the median must have gone up if the mean went up. Can you think of a counterexample with just three numbers?
- Did you just work out how often the alarm goes off when there’s a fire, or how often there’s a fire when the alarm goes off?
- Could our conversion rate have gone down even if it went up on both mobile and desktop?
- How many people would we have to persuade to stay for the retention program to pay for itself? And how many were we expecting to leave in the first place?
- How many other correlations did you look at before you found this one?
- Just out of curiosity, what would you do differently if you knew the answer?

I drew on <a href="https://github.com/lstehlik2809/quantitative-intuition/blob/main/quantitative-intuition/references/sources.md" target="_blank" rel="noopener noreferrer" data-router-ignore="true">22 of Jacob’s blog posts</a> as well as some of the work of Douglas Hubbard, Scott Page, Sanjoy Mahajan and a few other authors. Half of the <a href="https://github.com/lstehlik2809/quantitative-intuition/blob/main/quantitative-intuition/references/cases.md" target="_blank" rel="noopener noreferrer" data-router-ignore="true">30 worked examples</a> are from People Analytics, including the one above. Here’s one from the other half. How come I can end up waiting, on average, more than eight minutes for a tram that runs, on average, every ten minutes? 🙂

If you feel like playing around with it, pick a question you’ve been meaning to put a number on and ask it in two separate chats, once with the skill and once without it. I’d be curious to hear how useful (or useless) you find it. And if you can’t find Skills in your ChatGPT account, there are a couple of other ways to try it in the <a href="https://github.com/lstehlik2809/quantitative-intuition#give-it-a-try" target="_blank" rel="noopener noreferrer" data-router-ignore="true">README</a>.

Here it is 👉 <a href="https://github.com/lstehlik2809/quantitative-intuition" target="_blank" rel="noopener noreferrer" data-router-ignore="true">https://github.com/lstehlik2809/quantitative-intuition</a>

And do check out <a href="https://putanumonit.com/2020/01/01/welcome/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Jacob’s blog</a>. Just be warned that it’s quite a rabbit hole. I went in to read a post about football and came out with a ChatGPT skill 🤓

<!-- RELATED:BEGIN -->
## Related notes
- [[how-well-did-my-posts-age|Which of my blog posts aged like wine and which like milk?]]
- [[value-added-modeling|Goals saved above expected… for managers?]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
- [[night-shift|Night Shift: A People Analytics Escape Room]]
- [[manager-effect-lab|Good manager or lucky team?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2027-01-02-quantitative-intuition/) on my blog.
