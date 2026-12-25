---
title: How to analyze employee survey results with less (selection) bias?
description: About a simple method for correcting non-response bias in employee survey analysis, based on causal inference, that estimates the average satisfaction if everyone had responded.
date: '2025-03-10'
tags:
- employee-survey
- causal-inference
- python
original: https://blog-about-people-analytics.netlify.app/posts/2025-03-10-psw-and-selection-bias-in-employee-surveys/
---

When analyzing employee survey results, do you systematically account for the fact that your response rate isn't 100% and that participation isn't random, as employees probably decide to participate based on their satisfaction levels—the very thing you're aiming to measure?

Personally, I haven't been rigorous about this. At best, I've checked the representativeness of survey respondents across various demographic factors. This allowed me to identify which groups within the organization were underrepresented and speculate which might be less satisfied, assuming less satisfied employees are less likely to participate (though it's possible the opposite scenario could be true as well!).

Recently, while exploring [propensity score weighting](https://pmc.ncbi.nlm.nih.gov/articles/PMC3144483/) (PSW) in the context of causal inference, I discovered that this method isn't only useful for reducing confounding bias but also selection bias. This makes it highly relevant for analysis of employee surveys, where a significant portion of the workforce often doesn't participate, and participation itself is likely linked to the very attitudes and behaviors you're investigating.

By modeling response behavior using demographic and other relevant variables and weighting responses inversely to the employees’ probability of participating, you can achieve a more accurate—neither overly optimistic nor pessimistic—estimate of average employee satisfaction, essentially approximating what you would observe if everyone had participated. (You can hear in this the echoes of causal inference—aiming to estimate a counterfactual scenario, one that didn't actually happen but is important to consider to make proper conclusions about the world).

The implementation isn't overly complex. If you're interested in a quick start, you can check out illustrative Python code I've prepared using dummy data that simulates employee responses with a non-random likelihood of participation.

First, let's prepare the data to fit our selection bias scenario—left-skewed engagement scores of 10,000 employees, along with demographic variables that influence the probability of employees' participation in the survey.

```r
# reticulate library for running Python in .Rmd file
library(reticulate)

```

```python
# importing libraries to be used
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt

# setting random seed for reproducibility
np.random.seed(2025)

# simulating employee data
n_employees = 10000

data = pd.DataFrame({
    "employee_id": np.arange(n_employees),
    "gender": np.random.choice(["Male", "Female"], size=n_employees, p=[0.5, 0.5]),
    "age": np.random.randint(20, 65, size=n_employees),
    "department": np.random.choice(["Manufacturing", "Sales", "IT", "HR"], size=n_employees, p=[0.4, 0.3, 0.2, 0.1]),
})

# defining base participation probability (100%)
data["base_prob"] = 1.0

# adjusting participation probability based on bias factors
data.loc[data["gender"] == "Female", "base_prob"] -= 0.2  # lower participation for females
data.loc[data["age"] < 30, "base_prob"] -= 0.35  # lower participation for younger employees
data.loc[data["department"] == "Manufacturing", "base_prob"] -= 0.4  # lower participation in Manufacturing

data["base_prob"] = np.clip(data["base_prob"], 0.1, 0.99)  # ensuring probabilities stay in a reasonable range

# simulating left-skewed engagement scores with beta distribution
raw_engagement = np.random.beta(a=2, b=10, size=n_employees) * 10  
raw_engagement = np.max(raw_engagement) - raw_engagement
# standardizing raw engagement scores to be between 0 and 10
raw_engagement = 10 * (raw_engagement - np.min(raw_engagement)) / (np.max(raw_engagement) - np.min(raw_engagement))

```

```python
# Common formatting for the four figures
from matplotlib.ticker import PercentFormatter

ink, slate, teal = "#182F3B", "#587187", "#006D59"

def survey_axes(title, subtitle, height, left=0.11):
    fig, ax = plt.subplots(figsize=(6.9, height), dpi=160)
    fig.subplots_adjust(left=left, right=.95, top=1-.86/height,
                        bottom=.64/height)
    fig.text(.02, 1-.08/height, title, size=15, color=ink,
             weight="bold", va="top")
    fig.text(.02, 1-.44/height, subtitle, size=11, color="#395160",
             va="top")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, colors=ink, labelsize=11, pad=6)
    ax.set_axisbelow(True)
    ax.set_xlabel("Engagement score (0–10)", color=ink, fontsize=12, labelpad=8)
    return fig, ax

# Show shares in half-point bins. Keep the full bounded scale.
fig, ax = survey_axes("Most initial scores are near the top of the scale",
                      "10,000 simulated employees  ·  Share in each half-point bin", 3.7)
ax.hist(raw_engagement, bins=np.arange(0, 10.5, .5),
        weights=np.ones(len(raw_engagement)) / len(raw_engagement),
        color="#155D73", edgecolor="white", linewidth=1)
_ = ax.set_xlim(0, 10)
_ = ax.set_xticks(range(11))
_ = ax.set_yticks([0, .05, .10, .15])
ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
ax.grid(axis="y", color="#DFE6EA")
plt.show()

```

![Simulated initial engagement scores for 10,000 employees on a zero to ten scale. Most scores are towards the high end.](./psw-and-selection-bias-in-employee-surveys/unnamed-chunk-3-1.png)

Now, let's introduce a negative correlation between the engagement score and participation probability and verify that employees who didn't participate indeed have lower engagement scores on average.

```python
# introducing correlation between engagement score and participation probability
data["engagement"] = raw_engagement + 5 * (data["base_prob"] - np.mean(data["base_prob"]))
data["engagement"] = np.clip(data["engagement"], 0, 10)  # keeping engagement scores in range

# simulating participation
data["participated"] = np.random.rand(n_employees) < data["base_prob"]
data['participated_num'] = data['participated'].astype(int)

# Keep individual scores, quartiles and distributions visible.
fig, ax = survey_axes("Respondents scored higher on average",
                      "Simulated scores  ·  Diamond = mean, box = middle 50%", 4.2, left=.25)
rng = np.random.default_rng(2025)
labels = []
for y, flag, name, color in [(1, True, "Respondents", teal),
                             (0, False, "Nonrespondents", slate)]:
    scores = data.loc[data["participated"] == flag, "engagement"].to_numpy()
    labels.append(f"{name}\nn = {len(scores):,}")
    cloud = ax.violinplot(scores, positions=[y+.12], vert=False,
                          widths=.74, showextrema=False)["bodies"][0]
    vertices = cloud.get_paths()[0].vertices
    vertices[:, 1] = np.maximum(vertices[:, 1], y+.12)
    cloud.set_facecolor(color)
    cloud.set_alpha(.48)
    ax.scatter(scores, y + rng.uniform(-.27, -.14, len(scores)),
               color=color, s=1, alpha=.25, edgecolors="none")
    ax.boxplot(scores, positions=[y], vert=False, widths=.16,
               showfliers=False, patch_artist=True,
               boxprops=dict(facecolor="white", edgecolor=color),
               medianprops=dict(color=color), whiskerprops=dict(color=color),
               capprops=dict(color=color))
    ax.scatter(scores.mean(), y, marker="D", s=42, color=color, zorder=4)
    ax.text(scores.mean(), y+.55, f"{scores.mean():.2f}", ha="center",
            color=color, weight="bold", fontsize=12)

_ = ax.set_yticks([1, 0], labels)
_ = ax.set(ylim=(-.4, 1.77), xlim=(-.05, 10.05), xticks=range(11))
ax.grid(axis="x", color="#DFE6EA")
plt.show()

```

![In this simulation, respondents had higher average engagement than nonrespondents. Each cloud shows the group distribution, box and individual scores.](./psw-and-selection-bias-in-employee-surveys/unnamed-chunk-4-3.png)

We can clearly see in the raincloud plots above that non-participants indeed have significantly lower engagement scores than participants. This discrepancy naturally results in a difference between the average engagement score of the full population and that of our observed, biased sample, as illustrated in the chart below.

```python
# computing engagement means before adjustment for the full population and observed sample
observed_mean = data.loc[data["participated"], "engagement"].mean()
true_mean = data["engagement"].mean()

# Use the same zoomed scale before and after weighting.
def compare_means(weighted=None):
    rows = [("All employees", true_mean, ink, "s"),
            ("Respondents", observed_mean, slate, "o")]
    title = "The survey overstates average engagement"
    if weighted is not None:
        rows.append(("Weighted survey", weighted, teal, "D"))
        title = "Weighting brings the estimate closer"
    fig, ax = survey_axes(title,
        "Simulated means  ·  Dashed line marks the full population mean",
        3.25 if weighted is None else 3.95, left=.27)
    ax.axvline(true_mean, color=ink, ls="--", lw=1.1)
    for y, (name, value, color, shape) in enumerate(rows):
        ax.plot([true_mean, value], [y, y], color=color, lw=2)
        ax.scatter(value, y, marker=shape, color=color, s=74, zorder=3)
        ax.annotate(f"{value:.2f}", (value, y), xytext=(11, 0),
                    textcoords="offset points", va="center", color=color,
                    size=12, weight="bold")
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.set_ylim(len(rows)-.5, -.5)
    ax.set_xlim(7.5, 8.5)
    ax.set_xticks(np.arange(7.5, 8.51, .2))
    ax.grid(axis="x", color="#DFE6EA")
    plt.show()

compare_means()

```

![Respondents averaged 8.23 out of ten, compared with 7.78 for the full simulated population.](./psw-and-selection-bias-in-employee-surveys/unnamed-chunk-5-5.png)

To improve our estimation, let's use PSW, which will enable us to approximate a scenario in which all employees participate, while relying solely on data from participating employees.

```python
# fitting logistic regression to estimate propensity scores
X = pd.get_dummies(data[["gender", "age", "department"]], drop_first=True)
y = data["participated"].astype(int)
logit = LogisticRegression()
logit.fit(X, y)

# computing propensity scores (predicted probabilities of participation)
data["propensity_score"] = logit.predict_proba(X)[:, 1]
data["weight"] = 1 / data["propensity_score"]  # Inverse probability weighting
data["weight"] = np.clip(data["weight"], 1, 5)  # Prevent extreme weights

# computing weighted engagement mean for observed sample
weighted_mean = np.average(data.loc[data["participated"], "engagement"], weights=data.loc[data["participated"], "weight"])

# displaying results
print(f"True engagement mean (full population): {true_mean:.2f}")
print(f"Observed engagement mean (biased sample): {observed_mean:.2f}")
print(f"Weighted engagement mean (after adjustment): {weighted_mean:.2f}")

# Add the adjusted estimate to the previous comparison.
compare_means(weighted_mean)

```

As the numbers and chart above clearly show, using PSW has brought our estimation much closer to the average engagement of the full population, as if all employees had participated in the survey. However, the accuracy of this adjustment depends on how well we can model the probability of participation using available variables and the extent to which participation probability is systematically related to engagement scores in ways that our model can adjust for. In a real-world scenario, the results may not be as precise as in this simulation, where we have full control over the conditions. Nonetheless, PSW typically reduces bias, bringing estimates closer to the true engagement level, provided key assumptions hold.

Have you tried similar methods in your employee survey analyses? What's your experience been like? Any caveats, lessons learned, or warnings you'd share?

## Figures

![Weighting responses reduced the estimated mean from 8.23 to 7.84, closer to the known population mean of 7.78 in this simulation.](./psw-and-selection-bias-in-employee-surveys/unnamed-chunk-6-7.png)

<!-- RELATED:BEGIN -->
## Related notes
- [[cross-lagged-panel-modeling|Getting (more) causal insights from employee survey data (without an RCT)]]
- [[importance-vs-satisfaction|Before weighting employee priorities, test what the rating actually means]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
- [[rwa|RWA – A go-to tool for key drivers analysis of employee survey data?]]
- [[you-said-we-did|‘You Said, We Did’ matters - maybe just not as distinctly as we assume]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2025-03-10-psw-and-selection-bias-in-employee-surveys/) on my blog.
