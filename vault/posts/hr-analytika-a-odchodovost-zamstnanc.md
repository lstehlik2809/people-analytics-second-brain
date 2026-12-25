---
title: HR analytika a odchodovost zaměstnanců
description: Které faktory přispívají k odchodovosti zaměstnanců a u kterých konkrétních zaměstnanců je zvýšené riziko, že firmu během několika příštích měsíců opustí? Na tyto otázky se čím dál tím více firem snaží odpovědět pomocí analýzy dat o svých vlastních zaměstnancích. V tomto článku se prostřednictvím analytického nástroje R a interaktivního dashboardu podíváme, jak může být tento druh HR analytického projektu pro firmy užitečný.
date: '2018-10-14'
tags:
- employee-turnover
- machine-learning
- dashboards
- people-analytics-practice
- web-apps
original: https://blog-about-people-analytics.netlify.app/posts/2018-10-14-hr-analytika-a-odchodovost-zamstnanc/
---

```r
# Nastaveni ceskeho jazyka
Sys.setlocale("LC_CTYPE", "czech")

```


## Co je to HR analytika?  

HR analytika ve své podstatě vychází ze známé zásady managementu, že **co nelze měřit, nelze ani (efektivně) řídit a zlepšovat**, a aplikuje tuto zásadu na lidské zdroje. V několika posledních letech potom k tomu navíc přidává nadstavbu v podobě pokročilejších analytických postupů, které mají větší potenciál přijít s hlubšími vhledy a s doporučeními s větším efektem. Ale ať už využíváte pouze základní reporting nebo nějakou pokročilejší analytiku, cíl je vždy stejný – snažit se s pomocí dat a jejich analýzy žádoucím způsobem ovlivnit jednotlivé HR procesy, které organizacím pomáhají dosahovat jejich strategických cílů. Názorně to ilustruje níže uvedené schéma zachycující mechanismus propojující HR procesy s (nejen) finančními výsledky organizace ([Paauwe & Richardson, 1997](https://www.tandfonline.com/doi/abs/10.1080/095851997341621?journalCode=rijh20)).

![](./hr-analytika-a-odchodovost-zamstnanc/HR_Value_Chain.png)

HR analytika pomáhá optimalizovat nastavení tohoto mechanismu tím, že umožňuje nalézat odpovědi na některé klíčové otázky, jako např.:

* Kterými kanály se k nám dostávají ti nejlepší kandidáti?
* Jaké charakteristiky od sebe odlišují úspěšné a neúspěšné kandidáty?
* Které faktory přispívají k úspěšnému onboardingu?
* Která „kápéíčka“ mají nejsilnější vazbu na finanční výsledky firmy?
* Jaké tréninky vedou s nejvyšší pravděpodobností ke zlepšení pracovního výkonu?
* Které intervence mají největší dopad na zaměstnanci pociťovaný well-being nebo work-life balance?
* Co u zaměstnanců zvyšuje, nebo naopak snižuje míru jejich angažovanosti?
* Kde se v organizaci nachází izolovaná sila a úzká hrdla znemožňující efektivní komunikaci a spolupráci mezi jednotlivými zaměstnanci, týmy nebo i celými odděleními?
* Kdo představuje skrytý talent, který je potřeba podchytit a dále rozvíjet?  
* Kde lze očekávat odpor v souvislosti s plánovanými změnami ve firmě a kdo naopak může být jejich ambasadorem a katalyzátorem?
* Které faktory přispívají k odchodovosti zaměstnanců a u kterých konkrétních zaměstnanců je zvýšené riziko, že firmu během několika příštích měsíců opustí?


## Odchodovost zaměstnanců a její prediktory  

Právě posledně jmenovaný způsob využití HR analytiky často představuje jeden z prvních druhů HR analytických projektů, kterými se ve firmách s HR analytikou začíná, a to z dobře pochopitelného důvodu. S **nežádoucími odchody zaměstnanců** jsou totiž spojené [vysoké přímé i nepřímé náklady](http://login.bersin.com/uploadedFiles/021517-calculating-true-cost-voluntary-turnover.pdf), takže i poměrně mírné snížení odchodovosti zaměstnanců může představovat značnou úsporu, kterou ocení management každé firmy. Naléhavost tohoto problému navíc ještě zvyšuje současná fáze ekonomického cyklu s rekordně nízkou mírou nezaměstnanosti, která v kombinaci s různými on-line platformami na zprostředkování práce motivuje mnoho lidí k hledání nového místa, kde, jak doufají, bude práce zajímavější, smysluplnější a lépe placená a kde kolegové budou sympatičtější a šéfové inspirativnější. Viz také graf níže, který na datech z USA názorně dokládá těsnost vztahu mezi mírou nezaměstnanosti a mírou dobrovolné odchodovosti zaměstnanců (*r* = -0,95, *p* < 0,001 ).

```r
library(readxl)
library(tidyverse)

# Archivované tabulky BLS. Čísla měsíců získáme bez závislosti na jazyce systému.
nezam <- read_xlsx("BLS_Unemployment_Rates.xlsx", sheet = "Unemployment Rate",
                   skip = 1) %>%
  mutate(datum = lubridate::make_date(as.integer(str_sub(Month, -4)),
                                      match(substr(Month, 1, 3), month.abb))) %>%
  select(datum, nezamestnanost = Total)

odchody <- read_xlsx("BLS_Quits_Rates.xlsx", skip = 11) %>%
  pivot_longer(Jan:Dec, names_to = "mesic", values_to = "odchody",
               values_drop_na = TRUE) %>%
  mutate(datum = lubridate::make_date(Year, match(mesic, month.abb))) %>%
  select(datum, odchody)

data <- inner_join(nezam, odchody, by = "datum", relationship = "one-to-one") %>%
  arrange(datum)
stopifnot(!anyNA(data), all(data$datum == seq(min(data$datum), max(data$datum), by = "month")))
r <- cor(data$nezamestnanost, data$odchody)
graf <- data %>%
  pivot_longer(-datum, names_to = "ukazatel", values_to = "mira") %>%
  mutate(ukazatel = factor(ukazatel, c("nezamestnanost", "odchody"),
                            c("Míra nezaměstnanosti", "Míra dobrovolné odchodovosti")))

ink <- "#182F3B"
petrol <- "#155D73"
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

ggplot(graf, aes(datum, mira, colour = ukazatel)) +
  geom_line(linewidth = 0.9) +
  facet_wrap(~ ukazatel, ncol = 1, scales = "free_y") +
  scale_colour_manual(values = c(slate, petrol)) +
  scale_y_continuous(labels = scales::label_number(suffix = " %", decimal.mark = ","),
                     breaks = scales::breaks_pretty(n = 4)) +
  scale_x_date(breaks = as.Date(paste0(seq(2001, 2017, 2), "-01-01")),
               date_labels = "%Y", expand = expansion(mult = c(0.03, 0.02))) +
  labs(title = "Při vyšší nezaměstnanosti lidé méně často odcházeli",
       subtitle = paste0("USA   ·   prosinec 2000 až leden 2018   ·   sezónně očištěno   ·   r = ",
                         formatC(r, digits = 2, format = "f", decimal.mark = ",")),
       x = NULL, y = NULL,
       caption = "Zdroj   U.S. Bureau of Labor Statistics   ·   Každý panel má vlastní stupnici.") +
  style +
  theme(legend.position = "none", panel.grid.major.x = element_blank(),
        panel.spacing = grid::unit(1.2, "lines"))

```

Vzhledem k palčivosti tohoto problému, který trápí nejednu firmu, není žádným velkým překvapením, že se tématu odchodovosti zaměstnanců věnovalo a stále věnuje velké množství různých studií. Takto např. na konci roku 2017 vyšla rozsáhlá meta-analýza od autorů [Rubensteina, Eberlyové a Leeho](https://onlinelibrary.wiley.com/doi/abs/10.1111/peps.12226), kteří syntetizovali výsledky více než 300 dílčích výzkumů týkajících se prediktorů odchodovosti. Můžeme se tak oprávněně ptát, co nového nám může přinést HR analytika zaměřená na odchodovost zaměstnanců realizovaná pouze v jediné organizaci. Nebylo vše podstatné k tomuto tématu již objeveno? (K této otázce viz např. [tento inspirativní a trochu provokativní článek](https://www.linkedin.com/pulse/predicting-turnover-stating-bleedin-obvious-hedegaard-rasmussen/) od [Thomase Rasmussena](https://www.linkedin.com/in/thomas-hedegaard-rasmussen-9b26043/).) Je pravda, že není příliš pravděpodobné, že při analýze vašich vlastních dat narazíte na nějaký naprosto nový faktor související s odchodovostí. Na druhou stranu je rovněž pravda, že každá organizace je v něčem jedinečná, takže některé z retenčních faktorů pro danou organizaci budou pravděpodobně více a jiné méně důležité. Tato informace o relativní důležitosti jednotlivých retenčních faktorů je potom klíčová při nastavování retenčního plánu a HR analytika může být při tomto velice nápomocná.


## Na důkazech založená pro-retenční opatření  

S pomocí <a href="https://lstehlik2809.github.io/Turnover-Analytics-Dashboard/" target="_blank" rel="noopener" data-router-ignore="true">tohoto dashboardu</a> - vytvořeného prostřednictvím [analytického nástroje R](https://www.r-project.org/) a za využití [ukázkových dat od společnosti IBM](https://www.ibm.com/communities/analytics/watson-analytics-blog/hr-employee-attrition/) - si můžete sami vyzkoušet, jak užitečné by pro Vás mohly být výstupy z takového HR analytického projektu zaměřeného na odchodovost zaměstnanců. Dashboard obsahuje informace, které pomáhají (nejen) managementu zodpovědět řadu klíčových otázek, které stojí na počátku každého účinného plánu na retenci zaměstnanců, jako např.:

* Kolik zaměstnanců nás ročně opouští?
* Které skupiny zaměstnanců odcházejí nejčastěji?
* Jaký je externí benchmark? Jsme na tom podobě jako konkurence v oboru?
* Představuje pro nás stávající úroveň odchodovosti závažný problém, a vyplatí se nám ho tedy řešit?
* Z jakých důvodů lidé obecně nejčastěji odcházejí ze zaměstnání?
* Jaké faktory přispívají k odchodu specificky našich zaměstnanců?
* Jaká pro-retenční opatření jsou obecně k dispozici?
* Jaká pro-retenční opatření bychom měli zvolit vzhledem k pravděpodobným důvodům odchodů našich zaměstnanců?  
* Na jaké skupiny zaměstnanců se především zaměřit z hlediska prevence jejich odchodovosti?
* U kterých konkrétních zaměstnanců existuje zvýšené riziko, že odejdou, a na jaké konkrétní retenční faktory se u nich zaměřit v rámci pravidelného stay interview?

Jak je z výše uvedeného výčtu otázek patrné, dashboard obsahuje informace, které při svém rozhodování mohou využít **nejen HR manažeři, ale také HR business partneři nebo přímo team-leadeři a linioví manažeři** jednotlivých týmů či oddělení. Kromě toho dashboard obsahuje také řadu technických detailů o použitém predikčním modelu a samotná data, které stojí v pozadí všech prezentovaných vizualizací a analýz. S jejich pomocí tak **HR/Business analytik** může např. hledat optimální způsob, jak nastavit skórovací algoritmus, aby se maximalizoval pozitivní efekt pro-retenčních opatření, nebo může v dostupných datech sám hledat nějaké další užitečné informace. Více viz již <a href="https://lstehlik2809.github.io/Turnover-Analytics-Dashboard/" target="_blank" rel="noopener" data-router-ignore="true">samotný dashboard</a>, z něhož můžete níže vidět několik screenshotů.

<figure style="margin-inline: 0; text-align: center;">

<a href="https://lstehlik2809.github.io/Turnover-Analytics-Dashboard/" target="_blank" rel="noopener" data-router-ignore="true">![Odchodovost podle pracovní pozice a počty odchodů v jednotlivých skupinách.](./hr-analytika-a-odchodovost-zamstnanc/DSHB1.png)</a>
<figcaption style="font-size: 0.85rem; line-height: 1.5; margin-top: 0.5rem;">Screenshot části dashboardu, která obsahuje různé řezy odchodovostí zaměstnanců, a dává tak dobrý přehled o tom, které skupiny zaměstnanců jsou odchodovostí nejvíce ohrožené.</figcaption>

</figure>

<figure style="margin-inline: 0; text-align: center;">

<a href="https://lstehlik2809.github.io/Turnover-Analytics-Dashboard/" target="_blank" rel="noopener" data-router-ignore="true">![Karta zaměstnance s odhadem rizika odchodu a šesti nejvýznamnějšími příspěvky ke skóre.](./hr-analytika-a-odchodovost-zamstnanc/DSHB2.png)</a>
<figcaption style="font-size: 0.85rem; line-height: 1.5; margin-top: 0.5rem;">Screenshot části dashboardu, která obsahuje informace o pravděpodobnosti odchodu jednotlivých zaměstnanců společně s dalšími informacemi, které mohou posloužit jako podklad pro individuální intervence s cílem předejít nežádoucím odchodům zaměstnanců.</figcaption>

</figure>

<figure style="margin-inline: 0; text-align: center;">

<a href="https://lstehlik2809.github.io/Turnover-Analytics-Dashboard/" target="_blank" rel="noopener" data-router-ignore="true">![Výkon predikčního modelu na testovacích datech, křivka ROC a graf liftu.](./hr-analytika-a-odchodovost-zamstnanc/DSHB3.png)</a>
<figcaption style="font-size: 0.85rem; line-height: 1.5; margin-top: 0.5rem;">Screenshot části dashboardu, která obsahuje informace o výkonu/kvalitě statistického modelu použitého k identifikaci významných prediktorů odchodovosti zaměstnanců a k odhadu pravděpodobnosti odchodu jednotlivých zaměstnanců.</figcaption>

</figure>

## Figures

![V USA se při růstu nezaměstnanosti snižovala míra dobrovolných odchodů. Měsíční řady mají korelaci −0,95.](./hr-analytika-a-odchodovost-zamstnanc/unnamed-chunk-2-1.png)

<!-- RELATED:BEGIN -->
## Related notes
- [[moneyball-v-hr-od-hr-analytiky-ke-sportovn-analytice-a-zpt|Moneyball v HR]]
- [[paygap|Firemní audit rozdílu mezi platy mužů a žen]]
- [[overview-of-predictors-of-voluntary-employee-turnover|Overview of predictors of voluntary employee turnover]]
- [[turnover-signal-and-noise|Nothing changed. The dashboard disagrees.]]
- [[causal-inference-in-people-analytics|Beyond prediction: Exploiting organizational events for causal inference in people analytics]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2018-10-14-hr-analytika-a-odchodovost-zamstnanc/) on my blog.
