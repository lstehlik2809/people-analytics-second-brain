---
title: Hot spots of collaboration overload and collaboration bottlenecks and how to find them
description: One of the most useful insights that can be gleaned from collaboration data is where hot spots of potential collaboration overload and/or collaboration bottlenecks may exist in a company. Such insight can be especially valuable these days, when many companies are trying to fight the upcoming economic downturn by achieving more with less.
date: '2022-09-17'
tags:
- collaboration
- network-analysis
- r
original: https://blog-about-people-analytics.netlify.app/posts/2022-09-17-collaboration-overload-and-bottlenecks/
---

One simple way to identify such hot spots is to compare the **outbound and inbound collaborative activities** in which teams or individuals participate. The greater the difference between the two in favor of inbound collaboration activities, the stronger the signal that collaboration overload and/or bottlenecks may be a problem for that team or individual.

To illustrate, take a look at the attached charts that show the patterns of collaboration between several teams via Slack. The distances between teams, the thickness, and the direction of the arrows between them tell us who is collaborating with whom and how much. The size of the nodes then represents the amount of inbound and outbound collaborative activities that the teams participate in, respectively. Based on the differences between them, the bar chart below shows us where the inbound collaboration activities outweigh the outbound ones the most, and therefore where the risk of collaboration overload and/or bottlenecks is greatest.


```r
# uploading libraries
library(tidyverse)
library(igraph)
library(ggraph)
library(patchwork)

# Read the local copy or download the article's source data.
data_file <- function(name) {
  if (file.exists(name)) return(name)
  path <- tempfile(fileext = paste0(".", tools::file_ext(name)))
  base <- "https://blog-about-people-analytics.netlify.app/posts/2022-09-17-collaboration-overload-and-bottlenecks/"
  download.file(paste0(base, name), path, mode = "wb", quiet = TRUE)
  path
}


# uploading data with nodes/ties based on the current frequency of communication via Slack
nodesR <- readr::read_csv(data_file("nodes.csv"), show_col_types = FALSE)
tiesR <- readr::read_csv(data_file("ties.csv"), show_col_types = FALSE)



# changing coding of individual nodes in the network
ties <- tiesR %>%
  dplyr::left_join(nodesR, by = c("from" = "id")) %>%
  dplyr::select(-from) %>%
  dplyr::rename(from = name) %>%
  dplyr::left_join(nodesR, by = c("to" = "id")) %>%
  dplyr::select(-to) %>%
  dplyr::rename(to = name) %>%
  dplyr::select(from, to, weight) %>%
  dplyr::mutate(
    from = stringr::str_to_title(from),
    to = stringr::str_to_title(to),
    from = stringr::str_replace(from, "Development", "Dev"),
    to = stringr::str_replace(to, "Development", "Dev"),
    from = stringr::str_replace(from, "Dev Management", "Dev - Management"),
    to = stringr::str_replace(to, "Dev Management", "Dev - Management")
  )

nodes <- nodesR %>%
  dplyr::select(-id) %>%
  dplyr::mutate(
    name = stringr::str_to_title(name),
    name = stringr::str_replace(name, "Development", "Dev"),
    name = stringr::str_replace(name, "Dev Management", "Dev - Management")
  )


# making the network from the data frame
g <- igraph::graph_from_data_frame(d = ties, vertices = nodes, directed = TRUE)

# setting name of the network
g$name <- "Collaboration via Slack"

stopifnot(nrow(nodes) == 15, nrow(ties) == 91,
          all(nodes$inoutDiff == nodes$inbound - nodes$outbound))
# Draw the same weighted layout twice. Numbers link teams to the bar chart.
set.seed(1234)
xy <- layout_with_fr(g, weights = E(g)$weight, niter = 50000)
nodes <- nodes %>% mutate(key = rank(-inoutDiff, ties.method = "first"))
V(g)$key <- nodes$key
positions <- create_layout(g, layout = "manual", x = xy[, 1], y = xy[, 2])
upper <- max(nodes$inbound, nodes$outbound)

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

network <- function(field, heading, pigment) {
  ggraph(positions) +
    geom_edge_link(aes(width = weight, alpha = weight,
                       end_cap = circle(0.7 + 7 * sqrt(.data[[paste0("node2.", field)]] / upper), "mm")),
                   colour = slate, arrow = grid::arrow(length = unit(1.45, "mm"),
                                                       type = "closed")) +
    scale_edge_width(range = c(0.18, 1.4)) +
    scale_edge_alpha(range = c(0.26, 0.94)) +
    geom_node_point(aes(size = .data[[field]]), colour = pigment) +
    scale_size_area(max_size = 14, limits = c(0, upper)) +
    geom_node_text(aes(label = key), colour = "white", fontface = "bold", size = 3.5) +
    scale_x_continuous(expand = expansion(mult = 0.105)) +
    scale_y_continuous(expand = expansion(mult = 0.105)) +
    labs(title = heading) +
    theme_void() +
    theme(legend.position = "none", plot.title = element_text(
      size = 14, face = "bold", colour = pigment, hjust = 0.5))
}

received <- network("inbound", "Messages received", petrol)
sent <- network("outbound", "Messages sent", rust)
bars <- nodes %>% mutate(y = 16 - key) %>%
  ggplot(aes(inoutDiff, y)) +
  geom_vline(xintercept = 0, colour = ink) +
  geom_col(aes(fill = inoutDiff > 0), orientation = "y", width = 0.55) +
  geom_text(aes(label = sprintf("%+d", inoutDiff),
                hjust = ifelse(inoutDiff > 0, -0.15, 1.15)), colour = ink, size = 4) +
  annotate("text", x = c(-145, 145), y = 16, label = c("More sent", "More received"),
           colour = c(rust, petrol), size = 4.5, fontface = "bold") +
  scale_fill_manual(values = c("TRUE" = petrol, "FALSE" = rust)) +
  scale_y_continuous(breaks = 16 - nodes$key, labels = paste(nodes$key, nodes$name, sep = "   ")) +
  scale_x_continuous(limits = c(-310, 310), breaks = seq(-200, 200, 100)) +
  labs(x = "Messages received minus messages sent", y = NULL,
       caption = "Arrows follow the file’s from/to order (lower to higher team ID).\nThe bars use the separate totals for messages received and sent.") +
  style + theme(axis.text.y = element_text(size = 11.5))

wrap_elements(full = received + sent) / bars +
  plot_layout(heights = c(1, 1.58)) +
  plot_annotation(title = "Where do incoming Slack messages pile up?",
                  subtitle = "Circle area shows message volume on a shared scale. Thicker links\nindicate more collaboration. Numbers identify the teams below.",
                  theme = style)

```

![Networks share positions for 15 teams and show all 91 links. Development management received 203 more messages than it sent, and frontend development received 179 more. Arrows follow file order.](./collaboration-overload-and-bottlenecks/unnamed-chunk-1-1.png)


We see that the “hottest” hot spots are in teams Dev-Management and Dev-Frontend. While this is not definitive proof that we have real problems in these two specific teams, it should be a strong enough signal to take notice and try to verify our suspicion with additional information, such as checking some relevant business metrics or simply asking a few people we know should be affected, if there is a problem. If the initial suspicion is confirmed, appropriate action should be taken, e.g. consider the relevance of some requests, possibly redirect them to other teams, automate some tasks, expand the team and recruit new people, etc.

For more tips on how to leverage collaboration data in the current uncertain economic times, I recommend reading the articles [Top 7 Collaboration Metrics to Utilize in an Economic Crisis](https://www.timeisltd.com/post/top-7-collaboration-metrics-to-utilize-in-an-economic-crisis) by [Jan Rezab](https://www.linkedin.com/in/janrezab/) and [Top 6 Metrics to measure during an economic downturn](https://www.linkedin.com/pulse/top-6-metrics-measure-during-economic-downturn-shwetha-pai/) by [Shwetha Pai](https://www.linkedin.com/in/shwethatpai/).

<!-- RELATED:BEGIN -->
## Related notes
- [[org-chart-and-collaboration|Org chart and collaboration]]
- [[overloaded-employees|Warning system for overloaded employees]]
- [[ai-and-collaboration-networks|What happens to collaboration when AI joins the team?]]
- [[change-detection|How to quickly navigate dashboard users to what they need to know?]]
- [[slack-batching|Always messaging]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2022-09-17-collaboration-overload-and-bottlenecks/) on my blog.
