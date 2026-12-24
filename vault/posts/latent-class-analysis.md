---
title: Latent Class Analysis of responses from employee surveys
description: How listening to a podcast about conspiracies and disinformation inspired me to try out a "new" statistical tool popular among sociologists.
date: '2023-06-19'
tags:
- psychometrics
- employee-survey
- r
original: https://blog-about-people-analytics.netlify.app/posts/2023-06-19-latent-class-analysis/
---

I recently listened to a podcast about a very interesting study about [conspiracies and disinformation in Czech society](https://www.investigace.cz/pocitani-neduvery/), and one of the authors of the study, [Matous Pilnacek](https://www.linkedin.com/in/matous-pilnacek-218b1a91), a sociologist, spoke very enthusiastically and positively during the interview about the analytical possibilities offered by [Latent Class Analysis](https://en.wikipedia.org/wiki/Latent_class_model) (LCA).

Not being a sociologist, among whom this tool is well-known, I was quite easily impressed and hooked 🙂 LCA allows probabilistic modeling of multivariate categorical data with the assumption that there are latent classes of people who are characterized by a common pattern of probabilities of responses to a set of questions on some categorical, e.g. Likert scale.

LCA is thus a natural fit for identifying subgroups of people with similar work views. Compared to other methods used in this context, such as Factor Analysis, k-means, or hierarchical clustering, it has several advantages:

* LCA can handle well categorical observed variables.
* LCA estimates probabilities of class membership, so it inherently incorporates uncertainty about which class each individual belongs to.
* LCA allows for meaningful analysis of missing answers or non-answers together with proper answers on a Likert scale.
* LCA provides a framework (via information criteria like BIC, AIC, or likelihood ratio tests) for comparing models with different numbers of classes.
* LCA’s output is intuitive and easy to interpret.

What follows, is a a small demonstration of this tool on artificial employee survey data accompanying the book [Predictive HR Analytics: Mastering the HR Metric](https://www.amazon.com/Predictive-HR-Analytics-Mastering-Metric/dp/0749484446) by Edwards & Edwards (2019). It contains the survey responses of 832 employees on a 1 ‘strongly disagree’ to 5 ‘strongly agree’ response scale for a following set of statements.  

```r
# uploading libraries
library(readxl)
library(DT)
library(tidyverse)

# uploading legend to the data
legend <- readxl::read_excel("./surveyResults.xls", sheet = "Legend") 

# user-friendly table with individual survey items
DT::datatable(
  legend %>% dplyr::mutate(Scale = as.factor(Scale)),
  class = 'cell-border stripe', 
  filter = 'top',
  extensions = 'Buttons',
  fillContainer = FALSE,
  rownames= FALSE,
  options = list(
    pageLength = 5, 
    autoWidth = TRUE,
    dom = 'Bfrtip',
    buttons = c('copy'), 
    scrollX = TRUE, 
    selection="multiple"
  )
)

```

<div class="data-table-preview"><p>Showing 20 of 29 rows and all 3 columns. <a href="https://blog-about-people-analytics.netlify.app/posts/2023-06-19-latent-class-analysis/">View the full interactive table in the original post</a>.</p><div style="overflow-x:auto;max-width:100%"><table><thead><tr><th>Scale</th><th>Item</th><th>Text</th></tr></thead><tbody><tr><td>Managerial motivation</td><td>ManMot1</td><td>My manager motivates me.</td></tr><tr><td>Managerial motivation</td><td>ManMot2</td><td>My manager knows how to get the most out of me.</td></tr><tr><td>Managerial motivation</td><td>ManMot3</td><td>My manager encourages me to do my best.</td></tr><tr><td>Managerial motivation</td><td>ManMot4</td><td>My manager is great.</td></tr><tr><td>Organizational citizenship behavior</td><td>ocb1</td><td>I work harder than my job requires.</td></tr><tr><td>Organizational citizenship behavior</td><td>ocb2</td><td>I put a huge amount of effort into my job.</td></tr><tr><td>Organizational citizenship behavior</td><td>ocb3</td><td>I help out my teammates.</td></tr><tr><td>Organizational citizenship behavior</td><td>ocb4</td><td>I go the extra mile.</td></tr><tr><td>Autonomy</td><td>aut1</td><td>I have the freedom to choose how I work.</td></tr><tr><td>Autonomy</td><td>aut2</td><td>I can decide how to work during the day.</td></tr><tr><td>Autonomy</td><td>aut3</td><td>I am given enough leeway to get the job done.</td></tr><tr><td>Procedural justice</td><td>Justice1</td><td>Procedures are fair here.</td></tr><tr><td>Procedural justice</td><td>Justice2</td><td>Procedures are applied fairly.</td></tr><tr><td>Procedural justice</td><td>Justice3</td><td>Procedures are the same for all.</td></tr><tr><td>Job satisfaction</td><td>JobSat1</td><td>I am satisfied in my job.</td></tr><tr><td>Job satisfaction</td><td>JobSat2</td><td>My job is good.</td></tr><tr><td>Quitting intentions</td><td>Quit1</td><td>I am thinking of leaving.</td></tr><tr><td>Quitting intentions</td><td>Quit2</td><td>I am ready to look for other work.</td></tr><tr><td>Quitting intentions</td><td>Quit3</td><td>I have looked for employment elsewhere in the last week.</td></tr><tr><td>Management</td><td>Man1</td><td>Management help workers out when they experience difficulties.</td></tr></tbody></table></div></div>

Before moving on to modeling, we first need to wrangle the data a bit - select the relevant variables, change their data type, and replace missing values with "Prefer Not to Say" reply category.  

```r
# uploading data
data <- readxl::read_excel("./surveyResults.xls", sheet = "Data")

# preparing the data for modeling
mydata <- data %>%
  dplyr::select(-sex:-ethnicity) %>%
  dplyr::mutate_all(as.character) %>%
  replace(is.na(.), "Prefer Not to Say") %>%
  dplyr::mutate_all(factor, levels = c("1", "2", "3", "4", "5", "Prefer Not to Say"))

```

Now we can proceed with the modeling. For this we will use `poLCA` R package. One of the parameters to be set is the expected number of classes. To choose the right number, we need to fit several LCA models with different numbers of classes and, based on information criteria such as BIC or AIC, choose the model with the best balance between model complexity and good fit to the data. Here, I set the parameter to the best value I determined earlier.   

```r
# uploading library
library(poLCA)

# specifying and running the model
set.seed(1234)
lca_model <- poLCA::poLCA(
  cbind(ManMot1, ManMot2, ManMot3, ManMot4, ocb1, ocb2, ocb3, ocb4, aut1, aut2, aut3, Justice1, Justice2, Justice3, JobSat1, JobSat2, Quit1, Quit2, Quit3, Man1, Man2, Man3, Eng1, Eng2, Eng3, Eng4, pos1, pos2, pos3)~1, 
  data = mydata, 
  nclass = 4, 
  nrep = 3,
  verbose = FALSE,
  graphs = FALSE
)

```

Let's check some of the outputs of the analysis: 1) probability of responses to individual items by people from different classes,  

```r
# looking at the model output
lca_model

```

2) probabilities of people belonging to individual classes,

```r
# probabilities of belonging to individual classes (first 10 rows)
head(lca_model$posterior, n = 10)

```

and 3) predicted belongings of people to the classes.

```r
# predicted belongings to the classes
lca_model$predclass

# checking the size of the classes
table(lca_model$predclass)

```

If we wanted to visualize the results using our own charts, for example, with full-stacked bar charts showing average probability of responses per scale and class, we need to do some data wrangling of information extracted from the fitted model.   

```r
# extracting information from the model for dataviz
scaleNames <- mydata %>% names()
classes <- 4
responsesDf <- data.frame()

for(s in scaleNames){
  
  df <- data.frame()
  
  counter <- 1
  
  for(v in 1:length(lca_model$probs[[s]])){
    
    p <- lca_model$probs[[s]][v]
    cl <- paste0("Class ", counter)
    
    supp <- data.frame(item = s, class = cl, p = p)
    
    df <- rbind(df, supp)
    
    if(counter < classes){
      
      counter <- counter + 1
      
    } else{
      
      counter <- 1
      
    }
    
  }
  
  df <- df %>%
    dplyr::mutate(choice = rep(c("Strongly Disagree","Disagree","Neither Agree nor Disagree","Agree","Strongly Agree","Prefer Not to Say"), each=classes))
  
  responsesDf <- rbind(responsesDf, df)
  
}

# computing size of individual classes
classCnts <- table(lca_model$predclass) %>% 
  as.data.frame() %>%
  dplyr::mutate(
    Var1 = as.character(Var1),
    Var1 =  paste0("Class ", Var1)
  ) %>%
  dplyr::rename(
    class = Var1,
    freq = Freq
    )

# final df for dataviz
datavizDf <- responsesDf %>%
  dplyr::mutate(
    scale = stringr::str_remove_all(item, "\\d"),
    choice = factor(choice, levels = c("Strongly Disagree","Disagree","Neither Agree nor Disagree","Agree","Strongly Agree","Prefer Not to Say"), ordered = TRUE),
    scale = case_when(
      scale == "aut" ~ "Autonomy",
      scale == "Eng" ~ "Engagement",
      scale == "JobSat" ~ "Job Satisfaction",
      scale == "Justice" ~ "Proc.Justice",
      scale == "Man" ~ "Management",
      scale == "ManMot" ~ "Mng.Motivation",
      scale == "ocb" ~ "OCB",
      scale == "pos" ~ "Org.Support",
      scale == "Quit" ~ "Quitting Intentions"
    )
    ) %>%
  dplyr::group_by(scale, class, choice) %>%
  dplyr::summarise(p = mean(p)) %>%
  dplyr::ungroup() %>%
  dplyr::left_join(classCnts, by = "class") %>%
  dplyr::mutate(class = stringr::str_glue("{class} (n = {freq})"))

```

In the resulting graphs, we quickly see that there is one class of people who often prefer not to give their opinion in an employee survey (Class 2), one class of people with a strongly negative view of their employment experience (Class 4), one class of people with a neutral to slightly negative view of work (Class 1), and one class of people with a neutral to positive view of work (Class 3).   

```r
ink <- "#182F3B"
teal <- "#006D59"
slate <- "#587187"
style <- theme_minimal(base_size = 13) +
  theme(
    plot.title.position = "plot",
    plot.title = element_text(size = 17, face = "bold", colour = ink),
    plot.subtitle = element_text(colour = "#395160", margin = margin(b = 12)),
    plot.caption.position = "plot",
    plot.caption = element_text(size = 11, colour = "#435969",
                                hjust = 0, margin = margin(t = 10)),
    axis.text = element_text(size = 12, colour = "#354C5B"),
    axis.title = element_text(colour = ink),
    axis.title.x = element_text(margin = margin(t = 7)),
    panel.grid.minor = element_blank(),
    panel.grid.major = element_line(colour = "#DFE6EA"),
    strip.text = element_text(size = 13, face = "bold", colour = ink, hjust = 0),
    plot.margin = margin(8, 12, 8, 8)
  )

# Keep the six response options in survey order within each bar.
profiles <- datavizDf %>%
  mutate(scale = recode(scale, "Proc.Justice" = "Procedural justice",
                        "Org.Support" = "Org. support",
                        "Mng.Motivation" = "Mgmt. motivation",
                        "Quitting Intentions" = "Intent to quit",
                        "Job Satisfaction" = "Job satisfaction"))

ggplot(profiles, aes(p, scale, fill = choice)) +
  geom_col(position = position_stack(reverse = TRUE), width = 0.77) +
  facet_wrap(~ class, ncol = 2) +
  scale_x_continuous(breaks = c(0, 0.5, 1), labels = scales::label_percent(),
                     expand = expansion(mult = c(0, 0.01))) +
  scale_y_discrete(limits = rev) +
  scale_fill_manual(
    values = c("#A74219", "#EDAC76", "#E1E5E8", "#72C3B5", teal, "#544180"),
    labels = c("Strongly disagree", "Disagree", "Neutral",
               "Agree", "Strongly agree", "Prefer not to say"),
    guide = guide_legend(nrow = 2, byrow = TRUE)
  ) +
  labs(title = "Class 2 stands out for declining to answer",
       subtitle = "Average response probability by survey scale and latent class",
       x = NULL, y = NULL, fill = NULL,
       caption = "Class sizes count employees assigned to their most likely class.") +
  style +
  theme(panel.grid.major = element_blank(),
        panel.spacing = grid::unit(2.3, "lines"),
        axis.text.y = element_text(size = 11.5),
        strip.text = element_text(margin = margin(b = 6, t = 5)),
        legend.position = "top", legend.justification = "left",
        legend.margin = margin(0, 0, 6, 0),
        legend.text = element_text(size = 11.5))
```

![Four classes of 386, 41, 162 and 243 employees. Class 2 frequently opts out, while Class 4 tends to disagree with positive statements.](./latent-class-analysis/unnamed-chunk-8-1.png)

It would certainly be possible to delve deeper into the results, but for a basic overview of the process of LCA and its outputs, this might be sufficient. If interested, a more detailed introduction to LCA can be found, for example, in [this practitioner's guide](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7746621/).

<!-- RELATED:BEGIN -->
## Related notes
- [[psychometric-network-analysis|Psychometric network analysis & employee survey data]]
- [[rwa|RWA – A go-to tool for key drivers analysis of employee survey data?]]
- [[cross-lagged-panel-modeling|Getting (more) causal insights from employee survey data (without an RCT)]]
- [[multilevel-modeling|Multilevel modeling in people analytics]]
- [[personas-based-on-ml-local-interpretation-algos|Personas based on ML local interpretation algorithms]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2023-06-19-latent-class-analysis/) on my blog.
