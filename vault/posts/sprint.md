---
title: Unpacking surprises in the women’s 100m World Championships
description: How surprising was Sha’Carri Richardson’s victory in the women’s 100m race at the World Athletics Championships in Budapest 2023? Let's check it out with some data.
date: '2024-09-04'
tags:
- fun-with-data
- project-management
- performance
- statistics
original: https://blog-about-people-analytics.netlify.app/posts/2024-09-04-sprint/
---

I just finished watching Netflix's excellent sport documentary [Sprint](https://www.imdb.com/title/tt28669701/), which shows the ups and downs of several top male and female sprinters during their 2023 season.

In the final episode, while discussing [Sha'Carri Richardson’s](https://en.wikipedia.org/wiki/Sha%27Carri_Richardson) victory in the women's 100m race at the World Athletics Championships in Budapest 2023, the reporter highlighted how surprising and exceptional her win was, especially considering she did not qualify directly for the final (i.e., by being among the top two in one of the semifinals).

The data enthusiast in me felt compelled to investigate just how surprising this achievement truly was. So, I examined the [data from the women's 100m finals and semifinals at all World Athletics Championships from 2001 to 2023](https://worldathletics.org/competition/calendar-results?hideCompetitionsWithNoResults=true&competitionGroupId=6), and used a slopegraph and a multilevel Spearman's rank correlation to analyze the consistency of finalists’ rankings across the finals and semis.

As the plot below illustrates, the consistency is relatively high (*r* = 0.8), but it's not absolute, which leaves room for some surprising wins, which are rare but not impossible. However, in Sha'Carri's case, imho, her victory doesn’t seem particularly surprising in light of the available data, as she moved “only” from third place in the semis to first in the final (which, of course, doesn’t make her victory any less remarkable).

```r
# uploading libraries
library(tidyverse)
library(correlation)

# Read the local copy or download the article's source data.
data_file <- function(name) {
  if (file.exists(name)) return(name)
  path <- tempfile(fileext = paste0(".", tools::file_ext(name)))
  base <- "https://blog-about-people-analytics.netlify.app/posts/2024-09-04-sprint/"
  download.file(paste0(base, name), path, mode = "wb", quiet = TRUE)
  path
}

data <- readxl::read_xlsx(data_file("sprint_data.xlsx"), sheet = 'female_100m')

mydata <- data %>%
  dplyr::select(-name) %>%
  dplyr::mutate(event = as.factor(event))

# computing multilevel Spearman correlation with a 99% interval analysis
c <- correlation::correlation(
  mydata,
  include_factors = TRUE,
  method = "spearman",
  multilevel = TRUE,
  bayesian = FALSE,
  ci = 0.99
)

# extracting correlation estimates
Spearman_r = c[1,3]
CI99L = c[1,4]
CI99H = c[1,5]

# preparing data for dataviz via slopegraph
dataviz_data <- data %>%
  dplyr::mutate(event = as.factor(event)) %>%
  dplyr::group_by(event) %>%
  dplyr::mutate(
    final_rank = rank(time_seconds_final, ties.method = "min", na.last = "keep"),
    semifinal_rank = rank(time_seconds_semifinal, ties.method = "min", na.last = "keep"),
  ) %>%
  dplyr::ungroup() %>%
  dplyr::mutate(
    athlete = row_number(),
    group = ifelse(final_rank < semifinal_rank, 'better', ifelse(final_rank > semifinal_rank, 'worse', 'same'))
  ) %>%
  tidyr::pivot_longer(
    cols = c(final_rank, semifinal_rank),
    names_to = "stage",
    values_to = "rank"
  ) %>%
  dplyr::mutate(
    highlight = ifelse(name=="Sha'Carri RICHARDSON" & event == 'World Athletics Championships, Budapest 2023', TRUE, FALSE)
  )

# Separate tied endpoints deterministically. Keep the integer ranks for all calculations.
lines <- dataviz_data %>%
  mutate(x = if_else(stage == "semifinal_rank", 1, 2)) %>%
  group_by(stage, rank) %>%
  arrange(athlete, .by_group = TRUE) %>%
  mutate(y = rank + if (n() == 1) 0 else seq(-0.2, 0.2, length.out = n()),
         y = if_else(highlight, as.numeric(rank), y)) %>%
  ungroup()
stopifnot(nrow(lines) == 184, sum(lines$highlight) == 2)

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

colours <- c(better = "#006D59", same = slate, worse = rust)
ggplot(lines, aes(x, y, group = athlete, colour = group)) +
  geom_hline(yintercept = 1:9, colour = "#DFE6EA", linewidth = 0.4) +
  geom_line(data = filter(lines, !highlight), alpha = 0.44, linewidth = 0.68) +
  geom_line(data = filter(lines, highlight), colour = ink,
            linewidth = 1.35, linetype = "dashed") +
  geom_point(data = filter(lines, highlight), colour = ink, size = 3.5) +
  scale_y_reverse(breaks = 1:9, limits = c(9.4, 0.08),
                  sec.axis = dup_axis(breaks = 1:9)) +
  annotate("text", x = 1, y = 0.32, label = "Semifinal", hjust = 0,
           colour = ink, fontface = "bold", size = 4.7) +
  annotate("text", x = 2, y = 0.32, label = "Final", hjust = 1,
           colour = ink, fontface = "bold", size = 4.7) +
  scale_x_continuous(breaks = NULL, expand = expansion(mult = 0.035)) +
  scale_colour_manual(values = colours, breaks = names(colours),
                      labels = c("Improved", "Unchanged", "Dropped")) +
  guides(colour = guide_legend(override.aes = list(linewidth = 2, alpha = 1))) +
  labs(title = "From the semifinals to the women’s 100 m final",
       subtitle = sprintf("World Championships, 2001–2023. The dashed line follows Sha’Carri\nRichardson in Budapest in 2023, from third to first.\nMultilevel Spearman correlation %.2f (99%% CI %.2f to %.2f).",
                          Spearman_r, CI99L, CI99H),
       x = NULL, y = NULL, colour = NULL,
       caption = "Each line is one finalist at one championship. Both ranks use the finalists\nin the data for that year. Tied times share the best rank. Endpoints are\nspread slightly to separate lines. Source  World Athletics.") +
  style +
  theme(legend.position = "top", legend.justification = "left",
        legend.margin = margin(0, 0, 6, 0), legend.text = element_text(size = 12),
        axis.text.y = element_text(face = "bold"), panel.grid = element_blank())

```

![Among 92 women’s 100 m finalist entries at 12 championships, the multilevel Spearman correlation is 0.80. Sha’Carri Richardson rose from third among finalists in the semifinals to first in the 2023 final.](./sprint/unnamed-chunk-1-1.png)

We could also ask how those who improved their rankings achieved this. Was it because they ran faster, or was it that their competitors ran slower in the final compared to the semis? A comparison of time differences between the finals and semis for those who improved, worsened, or maintained their ranking suggests that it's a combination of both. Those who improved or maintained their rankings tended to improve their times in the final, though the former group did so more significantly. Conversely, those who dropped in ranking generally ran slower in the final in comparison with the semi.

```r
# uploading library
library(ggdist)

# preparing data for dataviz
compa_data <- data %>%
  dplyr::mutate(event = as.factor(event)) %>%
  dplyr::group_by(event) %>%
  dplyr::mutate(
    final_rank = rank(time_seconds_final, ties.method = "min", na.last = "keep"),
    semifinal_rank = rank(time_seconds_semifinal, ties.method = "min", na.last = "keep"),
  ) %>%
  dplyr::ungroup() %>%
  dplyr::mutate(
    athlete = row_number(),
    group = ifelse(final_rank < semifinal_rank, 'Better Ranking', ifelse(final_rank > semifinal_rank, 'Worse Ranking', 'Same Ranking')),
    group = relevel(factor(group), ref = "Same Ranking"),
    diff = time_seconds_final - time_seconds_semifinal
  )

# Reuse the theme from the slopegraph. Spread points vertically only.
groups <- c("Better Ranking", "Same Ranking", "Worse Ranking")
colours <- c("Better Ranking" = "#006D59", "Same Ranking" = slate,
             "Worse Ranking" = rust)
cloud <- compa_data %>%
  mutate(y = 4 - match(group, groups)) %>%
  group_by(group, hundredths = round(100 * diff)) %>%
  mutate(offset = (row_number() - (n() + 1) / 2) * 0.06) %>%
  ungroup()
counts <- table(factor(cloud$group, groups))
stopifnot(sum(counts) == 92)

ggplot(cloud, aes(diff, y, group = group, colour = group, fill = group)) +
  ggdist::stat_halfeye(adjust = 0.5, justification = -0.28, scale = 0.325,
                       .width = 0, point_interval = "mean_qi",
                       orientation = "horizontal", position = position_nudge(y = 0.135), alpha = 0.5) +
  geom_vline(xintercept = 0, linewidth = 0.65, colour = ink) +
  geom_boxplot(width = 0.12, outlier.shape = NA, alpha = 0.25, orientation = "y") +
  geom_point(aes(y = y - 0.265 + offset), size = 1.95, alpha = 0.86) +
  scale_colour_manual(values = colours) +
  scale_fill_manual(values = colours) +
  scale_y_continuous(breaks = 3:1,
                     labels = sprintf("%s\n(n = %d)", c("Improved", "Unchanged", "Dropped"), counts),
                     expand = expansion(add = c(0.34, 0.84))) +
  scale_x_continuous(breaks = seq(-0.5, 0.5, 0.1)) +
  coord_cartesian(ylim = c(0.49, 3.65), expand = c(bottom = FALSE, top = FALSE)) +
  labs(title = "Did finalists run faster in the final?",
       subtitle = "Women’s 100 m, World Championships 2001–2023. Groups show the\nchange in rank. Left of zero is faster, right of zero is slower.",
       x = "Final time minus semifinal time (seconds)", y = NULL,
       caption = "Each dot below a box is one finalist. Boxes show the middle 50% and\nthe median. The dot under each density marks the mean.\nSource  World Athletics.") +
  style

```

![Final minus semifinal times are shown for 26 improved, 42 unchanged and 24 lower rankings. Negative differences indicate faster final times. The vertical line marks no change.](./sprint/unnamed-chunk-2-1.png)

Not sure if there are any deeper lessons to be drawn from these results, perhaps just that while patterns and predictability exist, there is always room for surprises, the awareness of which can help nurture resilience and flexibility, key qualities for navigating uncertain environments. But maybe I just have a limited imagination, so feel free to share any suggestions for a better lesson 🙂

What I am 100% sure of, though, is that I enjoyed playing with the data a lot. If you'd like to play with them yourself, you can download them for both women and men from the two tables below.

<h3>Women's 100m Data</h3>

```r
library(DT)

DT::datatable(
      data,
      class = 'cell-border stripe', 
      filter = 'top',
      extensions = 'Buttons',
      fillContainer = FALSE,
      rownames= FALSE,
      options = list(
        pageLength = 5, 
        lengthMenu = c(5, 10, 15, 25),
        autoWidth = TRUE,
        dom = 'Blfrtip',
        buttons = c('copy', 'excel', 'csv'), 
        scrollX = TRUE, 
        scrollY = TRUE
      )
    )

```

<div class="data-table-preview"><p>Showing 20 of 92 rows and all 4 columns. <a href="https://blog-about-people-analytics.netlify.app/posts/2024-09-04-sprint/">View the full interactive table in the original post</a>.</p><div style="overflow-x:auto;max-width:100%"><table><thead><tr><th>name</th><th>time_seconds_final</th><th>time_seconds_semifinal</th><th>event</th></tr></thead><tbody><tr><td>Sha&#x27;Carri RICHARDSON</td><td>10.65</td><td>10.84</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Shericka JACKSON</td><td>10.72</td><td>10.79</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Shelly-Ann FRASER-PRYCE</td><td>10.77</td><td>10.89</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Marie-Josée TA LOU</td><td>10.81</td><td>10.79</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Julien ALFRED</td><td>10.93</td><td>10.92</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Ewa SWOBODA</td><td>10.97</td><td>11.01</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Brittany BROWN</td><td>10.97</td><td>10.97</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Dina ASHER-SMITH</td><td>11</td><td>11.01</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Tamari DAVIS</td><td>11.03</td><td>10.98</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Shelly-Ann FRASER-PRYCE</td><td>10.67</td><td>10.93</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Shericka JACKSON</td><td>10.73</td><td>10.84</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Elaine THOMPSON-HERAH</td><td>10.81</td><td>10.82</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Dina ASHER-SMITH</td><td>10.83</td><td>10.89</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Mujinga KAMBUNDJI</td><td>10.91</td><td>10.96</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Aleia HOBBS</td><td>10.92</td><td>10.95</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Marie-Josée TA LOU</td><td>10.93</td><td>10.87</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Melissa JEFFERSON</td><td>11.03</td><td>10.92</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Shelly-Ann FRASER-PRYCE</td><td>10.71</td><td>10.81</td><td>IAAF World Championships in Athletics 2019</td></tr><tr><td>Dina ASHER-SMITH</td><td>10.83</td><td>10.87</td><td>IAAF World Championships in Athletics 2019</td></tr><tr><td>Marie-Josée TA LOU</td><td>10.9</td><td>10.87</td><td>IAAF World Championships in Athletics 2019</td></tr></tbody></table></div></div>


<h3>Men's 100m Data</h3>

```r
data_males <- readxl::read_xlsx('sprint_data.xlsx', sheet = 'male_100m')

DT::datatable(
      data_males,
      class = 'cell-border stripe', 
      filter = 'top',
      extensions = 'Buttons',
      fillContainer = FALSE,
      rownames= FALSE,
      options = list(
        pageLength = 5, 
        lengthMenu = c(5, 10, 15, 25),
        autoWidth = TRUE,
        dom = 'Blfrtip',
        buttons = c('copy', 'excel', 'csv'), 
        scrollX = TRUE, 
        scrollY = TRUE
      )
    )


```

<div class="data-table-preview"><p>Showing 20 of 93 rows and all 4 columns. <a href="https://blog-about-people-analytics.netlify.app/posts/2024-09-04-sprint/">View the full interactive table in the original post</a>.</p><div style="overflow-x:auto;max-width:100%"><table><thead><tr><th>name</th><th>time_seconds_final</th><th>time_seconds_semifinal</th><th>event</th></tr></thead><tbody><tr><td>Noah LYLES</td><td>9.83</td><td>9.87</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Letsile TEBOGO</td><td>9.88</td><td>9.98</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Zharnel HUGHES</td><td>9.88</td><td>9.93</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Oblique SEVILLE</td><td>9.88</td><td>9.9</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Christian COLEMAN</td><td>9.92</td><td>9.88</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Abdul Hakim SANI BROWN</td><td>10.04</td><td>9.97</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Ferdinand OMANYALA</td><td>10.07</td><td>10.01</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Ryiem FORDE</td><td>10.08</td><td>9.95</td><td>World Athletics Championships, Budapest 2023</td></tr><tr><td>Fred KERLEY</td><td>9.86</td><td>10.02</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Marvin BRACY-WILLIAMS</td><td>9.88</td><td>9.93</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Trayvon BROMELL</td><td>9.88</td><td>9.97</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Oblique SEVILLE</td><td>9.97</td><td>9.9</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Akani SIMBINE</td><td>10.01</td><td>9.97</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Christian COLEMAN</td><td>10.01</td><td>10.05</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Abdul Hakim SANI BROWN</td><td>10.06</td><td>10.05</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Aaron BROWN</td><td>10.07</td><td>10.06</td><td>World Athletics Championships, Oregon 2022</td></tr><tr><td>Christian COLEMAN</td><td>9.76</td><td>9.88</td><td>IAAF World Championships in Athletics 2019</td></tr><tr><td>Justin GATLIN</td><td>9.89</td><td>10.09</td><td>IAAF World Championships in Athletics 2019</td></tr><tr><td>Andre DE GRASSE</td><td>9.9</td><td>10.07</td><td>IAAF World Championships in Athletics 2019</td></tr><tr><td>Akani SIMBINE</td><td>9.93</td><td>10.01</td><td>IAAF World Championships in Athletics 2019</td></tr></tbody></table></div></div>

<!-- RELATED:BEGIN -->
## Related notes
- [[female-survival-in-marital-disasters|Women, men, and sixteen sinking ships]]
- [[people-analytics-popularity-after-covid|The impact of the COVID pandemic on the popularity of people analytics]]
- [[nobel-prize-and-causal-inference-popularity|Did the Nobel Prize put causal inference on the public radar?]]
- [[segmentedregression|Modeling impact of the COVID-19 pandemic on people’s interest in work-life balance and well-being]]
- [[people-related-metrics-distribution|It's perfectly normal not to be normal]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2024-09-04-sprint/) on my blog.
