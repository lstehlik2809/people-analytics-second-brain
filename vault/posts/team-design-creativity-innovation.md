---
title: How should teams be designed to be creative and innovative?
description: A brief overview of the results of a meta-analysis on the relationship between team design and team creativity and innovation.
date: '2024-01-08'
tags:
- teams
- meta-analysis
- leadership-and-management
- diversity
- r
- python
original: https://blog-about-people-analytics.netlify.app/posts/2024-01-08-team-design-creativity-innovation/
---

If you are responsible for managing a team that is expected to be creative and come up with innovative solutions, you may be interested in the findings of [Byron et al.'s (2023)](https://onlinelibrary.wiley.com/doi/abs/10.1111/peps.12501) meta-analysis of team-design-related antecedents of team creativity and innovation. The meta-analysis aggregated results from 134 field studies (11,353 teams) and 35 student studies (2,485 teams) and revealed the following regularities, among others:

* Structuring teams to work interdependently (i.e. with greater interdependence of tasks and goals) is supportive of team creativity and innovation.
* Leaders providing autonomy to team members have teams that are more creative and innovative and this relationship is stronger when leaders emphasize team autonomy than when they emphasize the autonomy of individual team members.
* Related to the previous point, leaders who limit follower control also limit team creativity and innovation.
* Team size, demographic diversity, and job-related diversity show only a weak relationship with team creativity and innovation.
* Team task interdependence and supportive leadership are positively related to team creativity and innovation via processes of team collaboration (the extent to which team members work together to share information and knowledge) and team potency (the extent to which team members believe they can be effective).
* There is evidence for a curvilinear relationship between team tenure and team creativity and innovation. Specifically, when teams are relatively new (~1 yr), being together longer leads to a slight decrease in team creativity/innovation; when teams are of moderate tenure (~2.5 yrs), being together longer has no effect on team creativity/innovation; and, when teams are quite mature (~9 yrs), being together longer leads to an increase in team creativity/innovation.

```python
from pathlib import Path
import pandas as pd

# In R, run this Python block first with reticulate::repl_python() or in an R Markdown Python chunk.
filename = "metaanalysis_results.xlsx"
base = "https://blog-about-people-analytics.netlify.app/posts/2024-01-08-team-design-creativity-innovation/"
data = pd.read_excel(filename if Path(filename).exists() else base + filename)
data[["l95ci", "h95ci"]] = data["95CI"].str.split(",", expand=True).astype(float)
assert len(data) == 17 and data["P"].between(data["l95ci"], data["h95ci"]).all()
estimates = data[["Category", "Variable", "P", "l95ci", "h95ci"]].copy()

```


```r
library(reticulate)
library(tidyverse)

# Use the pandas table from the preceding Python chunk.
estimates <- py$estimates %>%
  rename(area = Category, variable = Variable, rho = P, l95 = l95ci, h95 = h95ci) %>%
  mutate(area = factor(area, c("Organizational support", "Task structure",
                               "Team composition")))

ink <- "#182F3B"
petrol <- "#155D73"
slate <- "#587187"
rust <- "#AD491C"

style <- theme_minimal(base_size = 13) +
  theme(
    text = element_text(colour = ink),
    plot.title.position = "plot", plot.caption.position = "plot",
    plot.title = element_text(size = 17, face = "bold", margin = margin(b = 6)),
    plot.subtitle = element_text(colour = "#395160", lineheight = 1.12,
                                 margin = margin(b = 13)),
    plot.caption = element_text(size = 11.5, colour = "#435969", hjust = 0,
                                lineheight = 1.12, margin = margin(t = 10)),
    axis.text = element_text(size = 12, colour = "#354C5B"),
    axis.title.x = element_text(margin = margin(t = 7)),
    panel.grid.minor = element_blank(), panel.grid.major.y = element_blank(),
    panel.grid.major.x = element_line(colour = "#DFE6EA", linewidth = 0.4),
    strip.text = element_text(size = 13, face = "bold", colour = ink, hjust = 0),
    legend.position = "none", plot.margin = margin(8, 12, 8, 8),
    plot.background = element_rect(fill = "white", colour = NA)
  )

ggplot(estimates, aes(rho, fct_reorder(str_wrap(variable, 26), rho))) +
  geom_vline(xintercept = 0, colour = ink, linewidth = 0.6) +
  geom_errorbar(aes(xmin = l95, xmax = h95), width = 0.23,
                colour = slate, linewidth = 0.65) +
  geom_point(aes(colour = rho < 0), size = 3.1) +
  geom_text(aes(label = if_else(rho == 0, "0.00", sprintf("%+.2f", rho)),
                colour = rho < 0), x = 0.96, hjust = 1, size = 4.4, fontface = "bold") +
  scale_colour_manual(values = c("TRUE" = rust, "FALSE" = petrol)) +
  scale_x_continuous(limits = c(-0.4, 0.97), breaks = seq(-0.4, 0.6, 0.2),
                     expand = expansion(add = 0.01)) +
  facet_wrap(~area, ncol = 1, scales = "free_y", space = "free_y") +
  labs(title = "Team design, creativity and innovation", subtitle = "Leadership that supports team autonomy has a positive association.\nControlling leadership has a negative one.",
       x = "Corrected mean correlation", y = NULL,
       caption = "Points show optimally weighted, corrected mean correlations. Bars show 95%\nconfidence intervals. Source  Byron et al. (2023), doi.org/10.1111/peps.12501") +
  style +
  theme(strip.background = element_rect(fill = "#EBF3F6", colour = NA),
        strip.text.x = element_text(hjust = 0, face = "bold", colour = petrol,
                                    margin = margin(5, 4, 5, 5)),
        panel.spacing.y = grid::unit(0.65, "lines"),
        axis.text.y = element_text(lineheight = 0.95))

```

![Across 17 factors, the corrected mean correlation is +0.36 for team autonomy support and −0.15 for controlling leadership. Bars show 95% confidence intervals.](./team-design-creativity-innovation/dataviz-1.png)

What might be the practical implications for managers?  

* Focus on selecting team members who are diverse in terms of job-related factors such as educational background.
* Ensure task and goal interdependence - design projects to require collaboration, provide team-level feedback, and create team accountability systems.
* When leading innovative teams, adopt an approach aimed at supporting and encouraging - not controlling - the team as a whole as opposed to the individuals within the team.
* Try to keep high-quality people in the team as team tenure is positively related to team creativity and innovation.

<!-- RELATED:BEGIN -->
## Related notes
- [[team-level-predictors-of-innovation|Team-level predictors of innovation at work]]
- [[tas-c-suit-teams|Insights from the Team Assessment Survey results of C-suite teams]]
- [[cognitive-diversity|Can there be too much cognitive diversity in teams?]]
- [[self-leadership|Self-Leadership: A New Superpower?]]
- [[causal-impact-of-leadership-skills|Novel way to measure leadership skills via causal inference (and AI)?]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2024-01-08-team-design-creativity-innovation/) on my blog.
