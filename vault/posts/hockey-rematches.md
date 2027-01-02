---
title: You can’t lose to the same team twice. Can you?
description: Czechia had just lost 5–1 to Canada at the World Juniors. I was hoping 20 years of ice hockey results would cheer me up.
date: '2027-01-02'
tags:
- fun-with-data
- bayesian-statistics
- cognitive-biases
- web-apps
original: https://blog-about-people-analytics.netlify.app/posts/2027-01-02-hockey-rematches/
---

We’re quite big on ice hockey in our family. And one of the things I keep hearing, usually shortly after we’ve lost a game, is that you can’t lose to the same team twice in the same tournament.

What I find slightly suspicious is that I can’t recall ever being particularly upset about us beating Canada in the preliminary round 😉

Our juniors <a href="https://www.iihf.com/news-press-releases/canada-wins-group-over-czechs" target="_blank" rel="noopener noreferrer" data-router-ignore="true">lost 5–1 to Canada on New Year’s Eve</a>. When I started looking into this, we could still meet them again if we <a href="https://www.iihf.com/news-press-releases/quarter-final-pairings-set" target="_blank" rel="noopener noreferrer" data-router-ignore="true">beat Sweden in the quarterfinals</a> (a rather big *if*) and Canada got past Slovakia. So I had a fairly clear idea of how I’d like this particular analysis to turn out.

Off the top of my head, I could think of two very good reasons to be optimistic. At the <a href="https://www.iihf.com/tournaments/2024/2024-iihf-ice-hockey-world-championship/games" target="_blank" rel="noopener noreferrer" data-router-ignore="true">2024 World Championship in Prague</a>, we lost 2–1 to the Swiss in a shootout and then beat them 2–0 in the final. At the <a href="https://www.iihf.com/tournaments/2026/2026-iihf-world-juniors/games" target="_blank" rel="noopener noreferrer" data-router-ignore="true">2026 World Juniors</a>, we lost 7–5 to Canada and beat them 6–4 in the semifinal.

It took me a little longer to recall what happened at the <a href="https://www.iihf.com/tournaments/2023/2022-iihf-world-juniors/games" target="_blank" rel="noopener noreferrer" data-router-ignore="true">2022 World Juniors</a>. We lost 5–1 to Canada in the preliminary round. If the score looks familiar, I’m afraid I have some bad news for you. We lost the semifinal 5–2.

OK, so you *can* lose twice. But is there anything to the idea that losing the first game improves your chances of winning the second one?

I went through the results of 19 men’s World Championships and 20 World Juniors played between 2007 and 2026. I started with the <a href="https://github.com/lstehlik2809/hockey-rematches/blob/main/results/rematches.csv" target="_blank" rel="noopener noreferrer" data-router-ignore="true">71 games</a> in which two teams from the same preliminary group met again in the playoffs. I included the bronze medal games.

The team that lost the first game won **35 of the 71 rematches**. I could probably have saved myself quite a bit of work by stopping here.

<figure>

![Of the teams that lost the first game, 5 of 8 won the quarterfinal, 10 of 24 the semifinal, 5 of 18 the bronze medal game and 15 of 21 the final.](./hockey-rematches/rematches.png)

</figure>

We Czechs had lost the first game on ten of those occasions. We won five of the rematches. Against Canada, we won one of three. You’ll have noticed how quickly I managed to come up with the one we won.

## Is 35 a lot?

Suppose Canada has a 90% chance of beating a particular opponent. If the two games are independent and the odds stay the same, there’s an 81% chance Canada wins both and a 1% chance the other team wins both. That leaves only an 18% chance of the teams splitting the two games.

Now suppose I tell you Canada lost the first game. How likely are they to win the second one?

Still 90%. If it was the other team that lost, I’d give them a 10% chance. So before getting too excited about those 35 wins, I’d quite like to know *who lost to whom*.

What odds would you have given us, for instance, against the Swiss in Prague? They finished the group stage one point ahead of us. They got two points for beating us in the shootout and we got one for losing it. Against the other six teams, **we both earned 15 points**.

My first attempt at estimating team strength was based on how the two teams had done against everybody else in their group. That gave me 32 expected wins in the 71 rematches. It also meant that if you’d asked me what I’d learned about the two teams from watching them play each other, my answer would have been “absolutely nothing”.

As a Czech fan, I can see the appeal of disregarding a 5–1 loss to Canada. But if two teams have done equally well against everybody else and one has just beaten the other, which one would you put your money on? I’d probably go with the one that won.

So I let the first game count as well. I used a Bayesian model that takes into account who beat whom and allows for the fact that the Canadian juniors are usually pretty good and that some years they’re considerably better than others. I also let the model estimate how much those differences in strength matter in the playoffs.

I left all 71 rematch results out of the calculation. Given what I knew about the teams, how many of those games would I have expected the losers to win anyway?

**About 27**. They won **35**.

<figure>

![The estimated number of wins is 26.6. The 35 wins observed sit at the upper end of the 95% predictive interval of 19 to 35 wins.](./hockey-rematches/expected.png)

</figure>

I was quite pleased with the result. Possibly a little too pleased 😉

## What about the Norwegians?

Wouldn’t it have made more sense to restrict the analysis to the top six countries? Did I really need to include games involving, say, Norway or Italy?

Italy hadn’t made it into the sample in the first place. Norway had played in two of those 71 rematches and won one of them.

Against <a href="https://www.iihf.com/tournaments/2026/2026-iihf-ice-hockey-world-championship/games/63-can-nor" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Canada</a>.

So much for my expertise in ice hockey 🙃

When both teams came from the <a href="https://github.com/lstehlik2809/hockey-rematches/blob/main/results/six.csv" target="_blank" rel="noopener noreferrer" data-router-ignore="true">traditional Big Six</a> (Canada, Czechia, Finland, Russia, Sweden and the US), the team that lost the first game won 27 of 50 rematches. Using only those 50 rematches to estimate the advantage made very little difference.

## What if I leave out the finals?

Of the 21 times the teams met again in the final, the loser of the first game won gold **15 times**. In the bronze medal games it was 5 of 18.

One of those 15 finals was the <a href="https://www.iihf.com/tournaments/2023/2023-iihf-world-juniors/games" target="_blank" rel="noopener noreferrer" data-router-ignore="true">2023 World Juniors</a>. We beat Canada 5–2 in the group and lost 3–2 in overtime in the final. It has just occurred to me that the Canadians are also allowed to use the saying.

When I put the 71 rematches back into the model, I could estimate how much of an advantage the losers seemed to have. For two evenly matched teams, it came to about **ten percentage points**. In other words, I’d give the loser of the first game about a 60% chance of winning the second one. There’s enough uncertainty around that estimate for a small disadvantage to be plausible as well.

Leave out the finals and the estimate drops by more than half. Leave out the bronze medal games and it gets quite a bit bigger.

It would have been nice if I’d thought of asking specifically about finals *before* looking at the results. As it happens, I picked the most interesting row in the first chart. I could hardly use the same 21 games to check whether I was on to something.

## What about the nine games I left out?

At the men’s World Championships from 2007 to 2011, there was a second round of group games before the playoffs. <a href="https://lstehlik2809.github.io/hockey-rematches/#nine" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Nine pairs of teams</a> first met there and then again in the playoffs. I’d only counted games in the first group phase.

In 2008, for instance, we lost <a href="https://stats.iihf.com/Hydra/132/IHM132E41_74_3_0.pdf" target="_blank" rel="noopener noreferrer" data-router-ignore="true">5–3 to Sweden</a> and then <a href="https://stats.iihf.com/Hydra/132/IHM132349_74_3_0.pdf" target="_blank" rel="noopener noreferrer" data-router-ignore="true">3–2 in overtime in the quarterfinal</a>. I’m sure I’d have felt much better had someone explained to me that the first loss didn’t count because it was in the wrong group 🙃

Then again, in 2011 we beat Russia <a href="https://stats.iihf.com/Hydra/261/IHM261E39_74_3_0.pdf" target="_blank" rel="noopener noreferrer" data-router-ignore="true">3–2</a> and then <a href="https://stats.iihf.com/Hydra/261/IHM261155_74_4_0.pdf" target="_blank" rel="noopener noreferrer" data-router-ignore="true">7–4 in the bronze medal game</a>. I’d quite like to count both of those.

**The same team won both games in all nine cases.**

So we Czechs are down to five wins in eleven rematches. Overall, it’s **35 wins in 80 rematches**, with about 30 expected.

How often would I get 35 or more wins with those same matchups if losing the first game didn’t help at all? According to my model, about 3 times out of 100 with the original 71 games and 14 times out of 100 with all 80.

The estimated advantage drops from ten percentage points to six. Leave out the finals as well and it’s pretty much zero.

<figure>

![The estimated advantage drops from 10.5 to 6.2 percentage points when both group phases count. Without finals the corresponding estimates are 4.5 and minus 0.8. All four 95% credible intervals include zero.](./hockey-rematches/rounds.png)

</figure>

## Would I put money on it?

I tried predicting the rematches at each tournament without using any of that tournament’s playoff results. Giving the losers of the first game a bit of extra credit improved my predictions slightly for the original 71 games. With all 80, it made them slightly worse.

So I think I’ll keep my money. The losers did a little better than I’d have expected, but I wouldn’t rule out luck. And even if there is a small advantage, I can’t tell you how much of it is *because* they lost. A coach might rest a few players in the group or put a different goalie in for the second game. And if you change the result of the first game, the two teams might never meet again.

## Which game did you think of?

One more question for my fellow Czech hockey fans. Can you think of a World Championship where we lost to the Swiss in the group and then played them again in the playoffs?

In 2013, we <a href="https://stats.iihf.com/Hydra/352/IHM352S18_74_3_0.pdf" target="_blank" rel="noopener noreferrer" data-router-ignore="true">lost 5–2 to Switzerland</a> in the group and <a href="https://stats.iihf.com/Hydra/352/IHM352358_74_3_0.pdf" target="_blank" rel="noopener noreferrer" data-router-ignore="true">2–1 in the quarterfinals</a>.

I wonder how many of us thought of that quarterfinal before we thought of the final in Prague. The saying worked in **15 of the 21 finals** and in **20 of the other 59 games**. If it’s mostly the finals we remember, I can see why we’d be inclined to believe it.

Being a psychologist by training, I should probably have thought of asking you that question *before* reminding you of the final in Prague 😉

If you’d like to check how selective your own memory is, I put together <a href="https://lstehlik2809.github.io/hockey-rematches/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">a little web app</a>. Pick a country and see which games you’d conveniently forgotten.

<figure>

<a href="https://lstehlik2809.github.io/hockey-rematches/" target="_blank" rel="noopener noreferrer" data-router-ignore="true">![Each puck is one playoff rematch. The team that lost the first game won 35 of the 80 rematches and lost again in 45.](./hockey-rematches/hockey-rematches.png)</a>
<figcaption><a href="https://lstehlik2809.github.io/hockey-rematches/#games" target="_blank" rel="noopener noreferrer" data-router-ignore="true">Explore all 80 rematches</a>. Each puck represents one game at the men’s Worlds or the World Juniors between 2007 and 2026.</figcaption>

</figure>

As for me, I’m going to have to find another reason to be optimistic the next time we play Canada.

Fortunately, we’ve already established that I’m quite good at remembering the games in which we beat them 😉

*For those of you who’d like to check my arithmetic, the <a href="https://github.com/lstehlik2809/hockey-rematches#how-to-reproduce-the-analysis" target="_blank" rel="noopener noreferrer" data-router-ignore="true">data, Python code and details of the Bayesian analysis</a> are on GitHub. I used Codex to help me compile and check the scores, run the analyses and build the app. I also got feedback from Claude Opus 5.6.*

P.S. Go Czechs! 🇨🇿🏒

<!-- RELATED:BEGIN -->
## Related notes
- [[quantitative-intuition|What does the Chinese national football team have to do with People Analytics?]]
- [[value-added-modeling|Goals saved above expected… for managers?]]
- [[coincidence-or-evidence|When does a coincidence become evidence?]]
- [[cultural-traveler|A nerdy way to choose your next holiday destination]]
- [[how-well-did-my-posts-age|Which of my blog posts aged like wine and which like milk?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2027-01-02-hockey-rematches/) on my blog.
