---
title: Big Five vs. HEXACO
description: Is one of them actually better at predicting work behavior?
date: '2025-09-02'
tags:
- personality
- big-five
- validity
- job-performance
- meta-analysis
- recruitment-and-selection
- python
original: https://blog-about-people-analytics.netlify.app/posts/2025-09-02-big-five-vs-hexaco/
---

One of my old work friends asked me recently whether I’d recommend a [Big Five–](https://en.wikipedia.org/wiki/Big_Five_personality_traits) or [HEXACO](https://en.wikipedia.org/wiki/HEXACO_model_of_personality_structure)-based psychometric tool for employee selection, with predictive validity as the main criterion. Not being a super-expert on this topic, I told her that AFAIK they’re more or less equivalent, with HEXACO having that extra Honesty–Humility dimension, so if counterproductive work behavior (CWB) is a big deal for them, HEXACO might have a slight edge over the Big Five.

To double-check my reasoning and advice, I dug into the available evidence and luckily came across a solid meta-analytic review by [Pletzer & Abrahams (2025)](https://www.sciencedirect.com/science/article/pii/S2352250X25000673) that compares the predictive validity of these two models for task performance and CWB, among other things.

Interestingly, when you look at the overlapping dimensions one by one, the Big Five seems to have a slight edge in predicting both task performance and CWB—see the charts based on the paper’s data below.

```r
# uploading library for using Python in RMarkdown
library(reticulate)
```

```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# Signed meta-analytic correlations from Pletzer & Abrahams (2025).
# Rows follow the labels below. Columns are Big Five and HEXACO.
traits = ["Conscientiousness", "Agreeableness", "Neuroticism /\nEmotionality",
          "Extraversion", "Openness", "Honesty–Humility"]
task = np.array([[ .19,  .24], [ .08,  .01], [-.07,  .03],
                 [ .10,  .08], [ .09,  .11], [np.nan,  .06]])
cwb = np.array([[-.31, -.33], [-.29, -.17], [ .16, -.08],
                [-.04, -.08], [-.07, -.05], [np.nan, -.35]])

# Compare magnitudes only. Honesty–Humility belongs to HEXACO alone.
models = ["Big Five", "HEXACO"]
colors = ["#155D73", "#AD491C"]
ink, muted, grid = "#182F3B", "#435969", "#DFE6EA"
y = np.array([5, 4, 3, 2, 1, -0.15])
fig, axes = plt.subplots(1, 2, figsize=(7.1, 7.25), dpi=192, facecolor="white")
fig.subplots_adjust(left=.299, right=.985, bottom=.155, top=.77, wspace=.16)
fig.text(.015, .95, "Big Five vs. HEXACO, one trait at a time",
         fontsize=18, weight="bold", color=ink)
fig.text(.015, .90, "Absolute meta-analytic correlations (|r|) for two work outcomes",
         fontsize=13.2, color=muted)
fig.legend(handles=[Patch(color=c, label=m) for c, m in zip(colors, models)],
           ncol=2, loc="center left", bbox_to_anchor=(.015, .85),
           fontsize=13, frameon=False, handlelength=1.1, borderaxespad=0)

for ax, values, title in zip(axes, [task, cwb], ["Task performance", "CWB"]):
    ax.set_title(title, fontsize=13.6, weight="bold", color=ink, loc="left", pad=10)
    ax.set_xlim(0, .46)
    ax.set_ylim(-.65, 5.55)
    ax.set_axisbelow(True)
    ax.set_xticks([0, .1, .2, .3, .4])
    ax.set_yticks(y)
    ax.set_yticklabels([])
    ax.tick_params(length=0, labelsize=11.5, colors=muted)
    ax.grid(axis="x", linewidth=.65, color=grid)
    ax.spines[:].set_visible(False)
    ax.axhline(.43, color="#A2BAC5", linewidth=.9)

    for j, color in enumerate(colors):
        for row, r in enumerate(values[:, j]):
            if np.isnan(r):
                continue
            # Center the single HEXACO bar in the last row.
            offset = 0 if row == len(traits) - 1 else (.17 if j == 0 else -.17)
            pos = y[row] + offset
            ax.barh(pos, abs(r), height=.26, color=color)
            ax.text(abs(r) + .011, pos, f"{abs(r):.2f}", va="center",
                    fontsize=12.5, color=color, weight="bold",
                    bbox=dict(facecolor="white", edgecolor="none", pad=.2))

for row, label in enumerate(traits):
    axes[0].text(-.89, y[row], label, transform=axes[0].get_yaxis_transform(),
                 va="center", color=ink, fontsize=13.3)

fig.text(.015, .073, "CWB = counterproductive work behavior. Larger |r| means a stronger link.",
         color=muted, fontsize=11.7)
fig.text(.015, .031, "Honesty–Humility is unique to HEXACO. Data from Pletzer & Abrahams (2025).",
         color=muted, fontsize=11.7)
plt.show()

```

![Absolute correlations for task performance and counterproductive work behavior (CWB). For each outcome Big Five has the larger correlation magnitude on three of five shared traits. Conscientiousness has the strongest link to task performance in both models (0.19 and 0.24). Honesty–Humility, unique to HEXACO, has the largest absolute correlation with CWB (0.35).](./big-five-vs-hexaco/unnamed-chunk-2-1.png)

*Note: The charts aren’t from the paper itself—I made them using the paper’s data, so any discrepancies are on me.*

But when you combine inter-correlations from the sample-size–weighted meta-analytic correlation matrix below and estimate overall explained variance, the conclusion flips: HEXACO outperforms the Big Five in predicting both CWB (20.1%* vs. 14.9%) and task performance (6.7% vs. 4.3%).

\* *When estimating the overall explained variance of outcome variables by individual personality models, using the formula $R^2 = R_{xy}^T R_{xx}^{-1} R_{xy}$, where $R_{xx}$ is the correlation matrix of the predictor traits (e.g., the 5x5 matrix for the Big Five) and $R_{xy}$ is the vector of correlations between each trait and the outcome (CWB or task performance), I obtained a slightly higher estimate of 20.3%. This could be due to a small bug in the code (see the snippet below), but since the other three estimates are identical, it may instead result from a minor typo in the authors’ paper.* 🤔

```python
import numpy as np

# --- Big Five Analysis for CWB ---

# Define the predictor inter-correlation matrix (Rxx) for the Big Five traits
# Order: Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism
R_xx_b5 = np.array([
    [1.00, 0.10, 0.25, 0.18, -0.08],
    [0.10, 1.00, 0.23, 0.27, -0.29],
    [0.25, 0.23, 1.00, 0.19, -0.34],
    [0.18, 0.27, 0.19, 1.00, -0.24],
    [-0.08, -0.29, -0.34, -0.24, 1.00]
])

# Define the vector of correlations between predictors and outcome (Rxy)
# CWB correlations for Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism
R_xy_b5 = np.array([-0.07, -0.31, -0.04, -0.29, 0.16])

# Calculate R-squared using the formula: R^2 = Rxy^T * Rxx^-1 * Rxy
R_xx_b5_inv = np.linalg.inv(R_xx_b5)
R_squared_b5 = R_xy_b5.T @ R_xx_b5_inv @ R_xy_b5


# --- HEXACO Analysis for CWB ---

# Define the predictor inter-correlation matrix (Rxx) for the HEXACO traits
# Order: Honesty-Humility, Emotionality, eXtraversion, Agreeableness, Conscientiousness, Openness
R_xx_hexaco = np.array([
    [1.00, 0.04, 0.01, 0.30, 0.20, 0.10],
    [0.04, 1.00, -0.14, -0.12, 0.03, -0.06],
    [0.01, -0.14, 1.00, 0.16, 0.17, 0.16],
    [0.30, -0.12, 0.16, 1.00, 0.07, 0.07],
    [0.20, 0.03, 0.17, 0.07, 1.00, 0.11],
    [0.10, -0.06, 0.16, 0.07, 0.11, 1.00]
])

# Define the vector of correlations between predictors and outcome (Rxy)
# CWB correlations for HH, E, X, A, C, O
R_xy_hexaco = np.array([-0.35, -0.08, -0.08, -0.17, -0.33, -0.05])

# Calculate R-squared
R_xx_hexaco_inv = np.linalg.inv(R_xx_hexaco)
R_squared_hexaco = R_xy_hexaco.T @ R_xx_hexaco_inv @ R_xy_hexaco


# --- Print Results ---
print("--- Replication of Explained Variance (R^2) for CWB ---")
print(f"Big Five Model: {R_squared_b5:.1%}")
print(f"HEXACO Model:   {R_squared_hexaco:.1%}")




# --- Big Five Analysis for Task Performance ---

# Define the predictor inter-correlation matrix (Rxx) for the Big Five traits
# This matrix remains the same as in the CWB analysis.
# Order: Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism
R_xx_b5 = np.array([
    [1.00, 0.10, 0.25, 0.18, -0.08],
    [0.10, 1.00, 0.23, 0.27, -0.29],
    [0.25, 0.23, 1.00, 0.19, -0.34],
    [0.18, 0.27, 0.19, 1.00, -0.24],
    [-0.08, -0.29, -0.34, -0.24, 1.00]
])

# Define the vector of correlations between predictors and outcome (Rxy)
# Task Performance correlations for Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism
R_xy_b5_tp = np.array([0.09, 0.19, 0.10, 0.08, -0.07])

# Calculate R-squared using the formula: R^2 = Rxy^T * Rxx^-1 * Rxy
R_xx_b5_inv = np.linalg.inv(R_xx_b5)
R_squared_b5_tp = R_xy_b5_tp.T @ R_xx_b5_inv @ R_xy_b5_tp


# --- HEXACO Analysis for Task Performance ---

# Define the predictor inter-correlation matrix (Rxx) for the HEXACO traits
# This matrix also remains the same.
# Order: Honesty-Humility, Emotionality, eXtraversion, Agreeableness, Conscientiousness, Openness
R_xx_hexaco = np.array([
    [1.00, 0.04, 0.01, 0.30, 0.20, 0.10],
    [0.04, 1.00, -0.14, -0.12, 0.03, -0.06],
    [0.01, -0.14, 1.00, 0.16, 0.17, 0.16],
    [0.30, -0.12, 0.16, 1.00, 0.07, 0.07],
    [0.20, 0.03, 0.17, 0.07, 1.00, 0.11],
    [0.10, -0.06, 0.16, 0.07, 0.11, 1.00]
])

# Define the vector of correlations between predictors and outcome (Rxy)
# Task Performance correlations for HH, E, X, A, C, O
R_xy_hexaco_tp = np.array([0.06, 0.03, 0.08, 0.01, 0.24, 0.11])

# Calculate R-squared
R_xx_hexaco_inv = np.linalg.inv(R_xx_hexaco)
R_squared_hexaco_tp = R_xy_hexaco_tp.T @ R_xx_hexaco_inv @ R_xy_hexaco_tp


# --- Print Results ---
print("--- Replication of Explained Variance (R^2) for Task Performance ---")
print(f"Big Five Model: {R_squared_b5_tp:.1%}")
print(f"HEXACO Model:   {R_squared_hexaco_tp:.1%}")


```

<div style="text-align:center">

![](./big-five-vs-hexaco/table.png)

</div>

The reason seems to be that HEXACO includes the extra Honesty–Humility trait (which captures ethical variance and is a decent predictor of negative workplace behaviors), shows higher predictive validity for the generally most predictive trait (Conscientiousness), and has less inter-correlation between traits (so their predictive power overlaps less).

Curious about others’ experiences with switching from the Big Five to HEXACO. What motivated the change for you, and was it worth it? Asking for a friend (and myself) 🙏🙂

<!-- RELATED:BEGIN -->
## Related notes
- [[personality-frameworks-contest|A showdown between the Big Five, Enneagram, MBTI, and astrology]]
- [[personality-and-work-engagement|Putting the "ideal" personality for high work engagement in a broader context]]
- [[life-success-personality-profiles|The Big Five and different ways of succeeding]]
- [[personality-and-cultural-values|We are probably more similar - and different - than expected]]
- [[job-personality-fit|Do people’s personalities vary across different jobs?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2025-09-02-big-five-vs-hexaco/) on my blog.
