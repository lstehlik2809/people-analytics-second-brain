---
title: Does your team belong among “light bulbs” or “wines”?
description: Sharing one learning from the awesome book Probably Overthinking It by Allen B. Downey.
date: '2024-02-26'
tags:
- employee-turnover
- statistics
- python
original: https://blog-about-people-analytics.netlify.app/posts/2024-02-26-expected-remaining-time/
---

For those interested in data analytics, I highly recommend the book [Probably Overthinking It](https://www.allendowney.com/blog/) by [Allen B. Downey](https://www.linkedin.com/in/allendowney/). It offers insightful details on the various, more or less known data analytical situations that one might encounter while using data to understand the world better or to make more informed decisions.

Even if you are not a beginner in data analytics, there is a good chance that you will come across some new and valuable insights, as it happened to me.

For example, as a people analytics practitioner, I found it particularly enlightening to examine the survival function - commonly used in employee attrition modeling - from the perspective of average remaining time and related concepts of *new better than used in expectation* (NBUE) vs. *new worse than used in expectation* (NWUE). From now on, for me, org units exhibiting NBUE and NWUE characteristics are "light bulbs" and "wines", respectively 😉

If you’re curious about how to get from survival function to average remaining time, check out the short snippets of Python code below that do the trick. It's not a big deal, but it can still save you some time 👇

First, let's upload the dummy data and create functions that allow us to estimate and display the survival curve and the corresponding expected remaining time curve.

```python
import numpy as np
import pandas as pd
from pathlib import Path
from plotnine import *
from sksurv.nonparametric import kaplan_meier_estimator

def load_team(team):
    filename = f"attrition_data_{team}.csv"
    base = "https://blog-about-people-analytics.netlify.app/posts/2024-02-26-expected-remaining-time/"
    data = pd.read_csv(filename if Path(filename).exists() else base + filename)
    assert data.event.dtype == bool and data.tenure_years.ge(0).all()
    return data

data_bulb = load_team("bulb")
data_wine = load_team("wine")

ink, petrol = "#182F3B", "#155D73"

def curve_chart(df, title, subtitle, ylabel, ticks, note, limits, labels, highlight):
    return (
        ggplot(df, aes("year", "estimate"))
        + geom_ribbon(aes(ymin="low", ymax="high"), fill="#C8E1EB")
        + geom_vline(xintercept=2, color="#607583", linetype="dashed", size=0.6)
        + geom_line(color=petrol, size=1.1)
        + annotate("point", x=2, y=highlight, color=petrol, size=3.5)
        + scale_x_continuous(breaks=ticks, expand=(0.015, 0))
        + scale_y_continuous(breaks=labels[0], labels=labels[1], expand=(0, 0))
        + coord_cartesian(ylim=limits)
        + labs(title=title, subtitle=subtitle, x="Years since joining", y=ylabel, caption=note)
        + theme_minimal()
        + theme(figure_size=(6.9, 4.55), dpi=192,
                plot_title=element_text(size=14, weight="bold", color=ink, ha="left"),
                plot_subtitle=element_text(size=11.5, color=petrol, ha="left"),
                plot_caption=element_text(size=9.8, color="#435969", ha="left"),
                axis_title=element_text(size=11.5, color=ink),
                axis_text=element_text(size=11, color=ink),
                panel_grid_major_x=element_blank(), panel_grid_minor=element_blank())
    )

def survival_plot(data, team):
    t, s, ci = kaplan_meier_estimator(data.event, data.tenure_years, conf_type="log-log",
                                      conf_level=0.95)
    # Duplicate the knots so both the curve and its bounds are step functions.
    year = np.repeat(np.r_[0, t], 2)[1:]
    def steps(values):
        return np.repeat(np.r_[1, values], 2)[:-1]
    df = pd.DataFrame(dict(year=year, estimate=steps(s), low=steps(ci[0]), high=steps(ci[1])))
    at_two = s[np.searchsorted(t, 2, side="right") - 1]
    last = int(t.max())
    at_risk = (data.tenure_years >= last).sum()
    ticks = range(0, last + 1, 1 if last <= 4 else 2)
    plot = curve_chart(
        df, f"{team}  ·  Probability of staying",
        f"An estimated {at_two:.0%} remain after 2 years.",
        "Probability of staying", ticks,
        f"Kaplan–Meier estimate with pointwise 95% confidence intervals.\n"
        f"{len(data):,} simulated employees. At year {last}, {at_risk} are still at risk.",
        (-0.01, 1.02), (np.arange(6)/5, [f"{i*20}%" for i in range(6)]), at_two
    )
    plot.draw(show=True)

def remaining_time(data, starts, horizon=2):
    # Restricted mean remaining time, conditional on staying past each start.
    # Integrate S(u) from t to t + horizon and divide by S(t).
    t, s = kaplan_meier_estimator(data.event, data.tenure_years)
    if starts.max() + horizon > t[-1]:
        raise ValueError("The chosen window extends past follow-up.")
    # S is right-continuous. Include the interval before the first event.
    t, s = np.r_[0, t], np.r_[1, s]
    areas = np.r_[0, np.cumsum(np.diff(t) * s[:-1])]
    def integral_at(u):
        j = np.searchsorted(t, u, side="right") - 1
        return areas[j] + s[j] * (u - t[j])
    at_start = s[np.searchsorted(t, starts, side="right") - 1]
    if np.any(at_start <= 0):
        raise ValueError("Conditional survival is undefined at this tenure.")
    return 12 * (integral_at(starts + horizon) - integral_at(starts)) / at_start

def remaining_plot(data, team, last_start, n_boot=500):
    # Same 24-month horizon in both teams. Stop before follow-up runs out.
    starts = np.arange(12 * last_start + 1) / 12
    estimates = remaining_time(data, starts)
    rng = np.random.default_rng(42)
    boot = np.array([
        remaining_time(data.iloc[rng.integers(len(data), size=len(data))], starts)
        for _ in range(n_boot)
    ])
    low, high = np.quantile(boot, [0.025, 0.975], axis=0)
    df = pd.DataFrame(dict(year=starts, estimate=estimates, low=low, high=high))
    two = estimates[24]
    plot = curve_chart(
        df, f"{team}  ·  Expected stay over the next 24 months",
        f"At 2 years of tenure, the estimate is {two:.1f} of the next 24 months.",
        "Expected months at the company", np.arange(0, last_start + 0.1, 0.5 if last_start == 2 else 2),
        f"For those still employed. A 24-month window cannot establish NBUE or NWUE.\n"
        f"Shading shows pointwise 95% bootstrap intervals ({n_boot} resamples).",
        (14, 24.15), (range(14, 25, 2), [str(n) for n in range(14, 25, 2)]), two
    )
    plot.draw(show=True)

```


Now let's estimate and visualize these two curves for a "light bulb" team (i.e., a team exhibiting the NBUE characteristic)...

```python
survival_plot(data_bulb, "Light bulbs")
remaining_plot(data_bulb, "Light bulbs", last_start=2)

```

... and now for a "wine" team (i.e., a team exhibiting, at least partially, the NWUE characteristic).

```python
survival_plot(data_wine, "Wines")
remaining_plot(data_wine, "Wines", last_start=10)

```

## Figures

![About 60% of the light bulb team remain after two years. Uncertainty rises near the end of follow-up.](./expected-remaining-time/bulb-1.png)

![For people still employed after two years, the expected time at the company over the following 24 months is 20.9 months.](./expected-remaining-time/bulb-2.png)

![About 82% of the wine team remain after two years. Follow-up extends to nearly thirteen years.](./expected-remaining-time/wine-5.png)

![For people still employed after two years, the expected time at the company over the following 24 months is 23.4 months.](./expected-remaining-time/wine-6.png)

<!-- RELATED:BEGIN -->
## Related notes
- [[how-well-did-my-posts-age|Which of my blog posts aged like wine and which like milk?]]
- [[tenure-vs-satisfaction|Simulating the "survivorship" effect in employee satisfaction data over time]]
- [[econml-and-employee-attriton|How to get causal interpretation for the Employee Attrition dataset?]]
- [[multilevel-modeling|Multilevel modeling in people analytics]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2024-02-26-expected-remaining-time/) on my blog.
