---
title: Strength-based development and power-law vs. normal distribution of performance
description: Does a power-law distribution of performance, as opposed to a normal distribution, support the concept of strength-based development?
date: '2024-01-02'
tags:
- job-performance
- learning-and-development
- statistics
- simulation
- python
original: https://blog-about-people-analytics.netlify.app/posts/2024-01-02-strength-based-development-and-distributions/
---

I just came across the notion that power-law distribution of performance, as opposed to normal distribution, supports the concept of strength-based development. The reasoning was that developing specific strengths can lead to greater success than trying to raise all skills to at least average level.

This was quite surprising to me as my impression was that it was just the opposite. Given the multiplicative nature of power-law distribution, one should - in addition to developing one's specific strengths - try to avoid having any of the contributing factors at zero or near-zero level, as anything multiplied by zero is still zero. Instead, a normal distribution with its additive nature would support the idea that one can compensate for one's weaknesses by excessively developing one's specific strengths.

To validate my impression, I ran a quick and dirty sim of where a person would rank with the same skill profile combining some excessive highs and lows with the middle grounds in a normal and power-law distribution of performance, respectively.

```python
import pandas as pd
import numpy as np
from scipy.stats import percentileofscore

# creating a dataframe with 7 random variables following a normal distribution
np.random.seed(0)
data = pd.DataFrame(np.random.normal(0, 1, (10000, 7)), columns=[f'var{i+1}' for i in range(7)])

# transforming these variables to the percentile scale
for col in data.columns:
    data[col] = data[col].rank(pct=True)

# Use only the seven skills for both scoring rules.
skills = data.copy()
data["sum"] = skills.sum(axis=1)
data["product"] = skills.prod(axis=1)

profile = [1, 0.95, 0.6, 0.4, 0.5, 0.05, 0.025]
profile_normal = sum(profile)
profile_powerlaw = np.prod(profile)
```

As you can see in the charts attached, the sim seems to support the notion that excessive strengths in the presence of excessive weaknesses help much more under the assumption of normally distributed performance.

```python
from plotnine import *


def performance_chart(scores, score, title, xlabel, bins, ticks, labels, note, upper=None):
    rank = percentileofscore(scores, score)
    # Use a common 0–100 percentile scale above each distribution.
    left, right = bins[0], bins[-1]
    marker = left + rank / 100 * (right - left)
    counts, _ = np.histogram(scores.clip(upper=upper), bins)
    bars = pd.DataFrame({"start": bins[:-1], "end": bins[1:],
                         "share": 100 * counts / len(scores)})
    high = bars["share"].max()
    petrol, ink = "#155D73", "#182F3B"
    return (
        ggplot(bars)
        + geom_rect(aes(xmin="start", xmax="end", ymax="share"),
                    ymin=0, fill="#94B9C9", color="white", size=0.25)
        + annotate("segment", x=score, xend=score, y=0, yend=1.07*high,
                   color=petrol, size=1.2)
        + annotate("segment", x=left, xend=right, y=1.4*high, yend=1.4*high,
                   color="#DCE5E9", size=2)
        + annotate("segment", x=left, xend=marker, y=1.4*high, yend=1.4*high,
                   color=petrol, size=2)
        + annotate("point", x=marker, y=1.4*high, color=petrol, size=3.5)
        + annotate("text", x=left, y=1.6*high, ha="left", size=12, color=petrol,
                   fontweight="bold", label=f"Profile ranks above {rank:.1f}% of 10,000 simulated people")
        + annotate("text", x=left, y=1.235*high, label="0%", ha="left", size=10)
        + annotate("text", x=right, y=1.235*high, label="100%", ha="right", size=10)
        + scale_x_continuous(breaks=ticks, labels=labels, expand=(0.012, 0))
        + scale_y_continuous(breaks=np.arange(0, high + 0.1, 2 if high < 20 else 10),
                             labels=lambda v: [f"{n:.0f}%" for n in v], expand=(0.02, 0))
        + labs(title=title, x=xlabel, y="Share of people", caption=note)
        + theme_minimal()
        + theme(figure_size=(6.9, 4.65), dpi=192,
                plot_title=element_text(size=16, weight="bold", color=ink, ha="left"),
                axis_text=element_text(size=11, color=ink),
                axis_title=element_text(size=12, color=ink),
                plot_caption=element_text(size=10, color=petrol, ha="left"),
                panel_grid_major_x=element_blank(), panel_grid_minor=element_blank())
    )

plot = performance_chart(
    data["sum"], profile_normal, "Adding skills puts the profile near the middle",
    "Sum of skill scores", np.linspace(0, 7, 36), range(8), list(map(str, range(8))),
    f"Dark line = profile score of {profile_normal:.3f}. Each bar spans 0.2 points."
)
plot.draw(show=True)
```

![The sum of the seven skills is 3.525. This profile outranks 51.3% of simulated people.](./strength-based-development-and-distributions/normal-performance-distribution-1.png)

```python
# Group all scores of 0.05 or more in the final bar to keep the long tail visible.
upper = 0.05
plot = performance_chart(
    data["product"], profile_powerlaw,
    "Multiplying skills puts it in the bottom quarter",
    "Product of skill scores", np.linspace(0, 0.052, 27),
    [0, 0.01, 0.02, 0.03, 0.04, 0.051], ["0", "0.01", "0.02", "0.03", "0.04", "0.05+"],
    f"Dark line = {profile_powerlaw:.7f}. Bars span 0.002, except for the open last bin.", upper=upper
)
plot.draw(show=True)
```

![The product of the same seven skills is 0.0001425. This profile outranks 22.4% of simulated people.](./strength-based-development-and-distributions/powerlaw-performance-distribution-3.png)

Given these results, one should feel motivated to identify among the mix of factors affecting one's performance those with multiplicative effect and try to bring them at least to the average level. The question is how one can easily identify which these are. Any tips?

<!-- RELATED:BEGIN -->
## Related notes
- [[people-related-metrics-distribution|It's perfectly normal not to be normal]]
- [[personality-and-non-linearities|Nonlinear relationships between personality traits and business outcomes seem to be the norm rather than the exception]]
- [[quantitative-intuition|What does the Chinese national football team have to do with People Analytics?]]
- [[insights-discovery-and-skills|Do Insights Discovery ‘colors’ relate to self-reported skills?]]
- [[how-personality-risks-co-occur|How personality risks co-occur?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2024-01-02-strength-based-development-and-distributions/) on my blog.
