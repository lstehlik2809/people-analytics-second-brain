---
title: Harnessing Bayesian analysis for business process simulation
description: A demonstration of how the outputs of Bayesian analysis can be used to simulate business processes while preserving inherent uncertainties.
date: '2023-09-17'
tags:
- bayesian-statistics
- simulation
- python
- decision-making
original: https://blog-about-people-analytics.netlify.app/posts/2023-09-17-bayesian-simulation/
---

One of the advantages of doing statistical analysis in a Bayesian framework is that its generative part makes it a natural fit for business process simulation, which incorporates all the uncertainties inherent in the statistical models we use to capture the patterns of interest.

Once the parameters of the models have been estimated, their corresponding posterior distributions can be easily sampled and used in combination with a range of input values to simulate the expected outcomes, including the associated uncertainty that needs to be taken into account when making decisions.

To illustrate, imagine, for example, that as a CHRO you want to estimate the number of potential new employees brought in by employees who choose to participate in a new referral program. Fortunately, you have data from a small, three-month pilot of this program in which you offered participation to a small random sample of employees. Using a combination of simple Binomial and Poisson models, you can easily arrive at a reasonable estimate of the outcome of interest when you introduce the program to a larger portion of the company.

Lets' implement this simple illustrative example with [PyMC](https://www.pymc.io/welcome.html), a probabilistic programming library for Python that allows users to build Bayesian models with a simple Python API and fit them using Markov chain Monte Carlo (MCMC) methods.

First, let's upload the data from the pilot program. The first table includes 150 employees who were randomly selected and offered participation in the pilot program. The second table then shows 42 employees who chose to participate in the program and the number of potential new employees they brought in.


```python
import pandas as pd

# table with all pilot nominees
nominees=pd.read_excel("./dataBayesSim.xlsx", sheet_name="nominees")

# table with all pilot participants
participants=pd.read_excel("./dataBayesSim.xlsx", sheet_name="participants")

# showing first few rows of the tables
nominees.head(5)
participants.head(5)

```

In order to estimate the expected number of new potential employees after the introduction of a new referral program to a larger part of the company, we want to model the probability that nominees actually participate in the program and the expected number of potential candidates that a participant brings in. To do this, we can fit Binomial and Poisson models to the data, respectively. As mentioned above, we will do this in a Bayesian framework that will make it easier to deal with uncertainty later in our simulation. A side note: for the sake of brevity, I omit the usual sanity checks that should be performed before drawing any conclusions from fitted models - e.g., checking for convergence of Markov chains or posterior predictive checks for how well the fitted models predict observed data.

Let's start with the first model. From the summary below, we see that the estimated probability of participating in the programme is between 0.21 and 0.35.

```python
import pymc as pm


# estimating the participation rate
nominated = nominees.shape[0]
participated = nominees['participation'].sum()

# setting up the model
with pm.Model() as participationModel:
  # assigning a flat Beta prior for p
  p = pm.Beta("p", alpha=1, beta=1)

  # defining likelihood
  obs = pm.Binomial("obs", p=p, n=nominated, observed=participated)

  # running mcmc
  idata = pm.sample(10000, tune=1000, chains=4, cores=1, random_seed=2025)

  # generating posterior predictive sample
  participationModelPosterior = pm.sample_posterior_predictive(idata, extend_inferencedata=True)
```


```python
import arviz as az

# trace plot showing the evolution of parameter vector over the iterations of Markov chain(s)
#az.plot_trace(idata, kind="trace", divergences="bottom", show=True)

# posterior predictive check
#az.plot_ppc(participationModelPosterior, num_pp_samples=500, random_seed=7, alpha=0.3, textsize=14, kind='kde', show=True)

# tabular and visual summary of the posterior probability distribution of the p parameter value
az.summary(idata).round(2)

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, StrMethodFormatter

def posterior_chart(draws, title, xlabel, percent=False, rollout=False):
    x = np.asarray(draws).ravel()
    if rollout:
        lo, center, hi = np.quantile(x, [0.25, 0.5, 0.75])
        summary = f"Median {center:,.0f}   ·   Middle 50% from {lo:,.0f} to {hi:,.0f}   ·   Mean {x.mean():,.0f}"
    else:
        lo, hi = az.hdi(x, hdi_prob=0.95)
        center = x.mean()
        fmt = ".1%" if percent else ".2f"
        summary = (f"Mean {center:{fmt}}   ·   95% HDI from {lo:{fmt}} to {hi:{fmt}}")

    ink, petrol = "#182F3B", "#155D73"
    fig, ax = plt.subplots(figsize=(6.9, 4.25))
    fig.subplots_adjust(left=0.11, right=0.97, bottom=0.23, top=0.77)
    fig.text(0.02, 0.91, title, fontsize=15, color=ink, weight="bold")
    fig.text(0.02, 0.825, summary, fontsize=12, color=petrol, weight="bold")
    # Include the exact interval boundaries among the histogram edges.
    edges = np.unique(np.r_[np.linspace(x.min(), x.max(), 43), lo, hi])
    heights, _, bars = ax.hist(x, bins=edges, density=True, color="#C6D5DD")
    for bar, left, right in zip(bars, edges[:-1], edges[1:]):
        if left >= lo and right <= hi:
            bar.set_facecolor("#71AABD")
    ax.axvline(center, color=petrol, lw=2)
    ax.spines[:].set_visible(False)
    ax.set_yticks([])
    ax.tick_params(length=0, colors=ink, labelsize=11, pad=6)
    if percent:
        ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    if rollout:
        ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.set_xlabel(xlabel, fontsize=11, color=ink, labelpad=7)
    foot = ("Shading shows uncertainty in the expected total for 1,500 nominees."
            if rollout else "Shading marks the 95% highest density interval of the posterior.")
    fig.text(0.02, 0.03, foot, fontsize=10, color="#435969")
    plt.show()

posterior_chart(idata.posterior["p"], "How many nominees will take part?",
                "Probability of participation", percent=True)
```

The second model then suggests that program participants brought in an average of 1.7 to 2.5 referrals.

```python
# setting up the Poisson model
with pm.Model() as referralModel:
  # weakly informative exponential prior for lambda parameter with mean 3
  lambda_ = pm.Exponential('lambda', 1/3)
  # alternative flat prior for lambda parameter
  #lambda_ = pm.Uniform('lambda', lower=0, upper=25)

  # Poisson likelihood
  y_obs = pm.Poisson('y_obs', mu=lambda_, observed=participants['referrals'])

  # running mcmc
  trace = pm.sample(10000, tune=1000, chains=4, cores=1, random_seed=2027)

  # generating posterior predictive sample
  referralModelPosterior = pm.sample_posterior_predictive(trace, extend_inferencedata=True)
```


```python
# trace plot showing the evolution of parameter vector over the iterations of Markov chain(s)
#az.plot_trace(trace, kind="trace", divergences="bottom", show=True)

# posterior predictive check
#az.plot_ppc(referralModelPosterior, num_pp_samples=500, random_seed=7, alpha=0.3, textsize=14, kind='kde', show=True)

# tabular and visual summary of the posterior probability distribution of the referral rate
az.summary(trace).round(2)

posterior_chart(trace.posterior["lambda"], "How many referrals per participant?",
                "Expected referrals per participant")
```

We can now sample the posterior distributions of the parameters `p` and `lambda`, insert them into the dataframe, and for each row/combination calculate the expected number of referrals brought in by participating employees when the program is rolled out to the entire population of 1500 employees. As you can see below, using the IQR, our CHRO can expect recruiters to reach 790 to 990 potential candidates once the new company-wide referral program is in place.      


```python
# Pair independent draws from the two posterior distributions.
posterior = pd.DataFrame({
    "p": idata.posterior["p"].values.ravel(),
    "lambda": trace.posterior["lambda"].values.ravel()
})
posterior["expectedReferrals"] = 1500 * posterior["p"] * posterior["lambda"]

posterior_chart(posterior["expectedReferrals"],
                "Expected referrals for 1,500 nominees",
                "Expected number of referrals", rollout=True)
```

![Median of 882 expected referrals for 1,500 nominees. The middle half of posterior estimates spans 787 to 988 referrals.](./bayesian-simulation/unnamed-chunk-6-5.png)

And it doesn't have to end there. For example, this estimate can be combined with other inputs, e.g. the cost of a new referral program, the cost of an alternative solution, etc., to make a better informed decision, taking into account the existing uncertainty.

## Figures

![Mean participation probability is about 28%. The 95% highest density interval runs from roughly 21% to 35%.](./bayesian-simulation/unnamed-chunk-3-1.png)

![Participants bring in an estimated 2.1 referrals each, with a 95% interval of roughly 1.7 to 2.5.](./bayesian-simulation/unnamed-chunk-5-3.png)

<!-- RELATED:BEGIN -->
## Related notes
- [[bayes-in-your-browser|Bayes in your browser]]
- [[retention-break-even|How many fewer people would have to quit for a retention pilot to pay for itself?]]
- [[bayesian-networks-in-people-analytics|Use of Bayesian networks in people analytics?]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
- [[bayesian-belief-updating|A visual introduction to Bayesian belief updating]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-09-17-bayesian-simulation/) on my blog.
