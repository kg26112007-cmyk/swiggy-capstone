# Chart Specification

Three charts that carry the decision. They are described here and not drawn; no image is submitted. Every table of values is copied from a file in outputs/. Money is in INR.

## Chart 1: Investment score by cuisine

- Question it answers: which cuisines deserve more catalog investment, and by how much?
- Chart type and rule: horizontal bar chart, because the rule for comparing values across categories is a bar chart.
- Axes: x axis is the investment score (a unitless blend of z-scores; 0 is the average cuisine); y axis lists the 12 cuisines, sorted from the highest score to the lowest.
- Baseline: zero. A bar's length shows the value, so a baseline other than zero makes lengths misleading. Scores below zero extend to the left of the zero line. A baseline other than zero would make the lie factor (size of effect shown in the graphic divided by size of effect in the data) differ from 1; at zero it is 1.
- Colour: hue marks category: the three picks in one blue, the other nine cuisines in grey. The palette is colour-blind friendly (blue and grey, with a value label printed at the end of every bar so colour is never the only signal). No rainbow.
- Values (from outputs/part_c_scores.csv):

| Cuisine | Score |
|---|---|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Chart 2: Mean orders per restaurant by price tier

- Question it answers: do Premium restaurants really get more orders than Mid-tier ones?
- Chart type and rule: vertical bar chart (comparison of four categories), with the four tiers in price order.
- Axes: x axis is the price tier (Budget below INR 300, Mid INR 300 to 599, Premium INR 600 to 999, Luxe INR 1000 or more, price for two); y axis is the mean monthly orders per restaurant (orders).
- Baseline: zero. If the y axis started at 100, the Premium bar would look much shorter than the Mid bar than it is: the true gap is 433.1409 - 325.3695 = 107.7714 orders, but the picture would show the same gap against a base of 325.3695 - 100 = 225.3695 instead of 325.3695, so the lie factor would be 325.3695 / 225.3695 = 1.4437, an exaggeration of about 44 percent. With a zero baseline the lie factor is 1.
- Colour: one hue (blue) for all bars, with saturation increasing from Budget to Luxe, because the tiers are ordered. The values are printed on the bars so the chart can be read without colour. No rainbow.
- Values (from outputs/part_b_tier_table.csv):

| Price tier | Restaurants | Mean monthly orders per restaurant |
|---|---|---|
| Budget | 427 | 361.4941 |
| Mid | 582 | 433.1409 |
| Premium | 203 | 325.3695 |
| Luxe | 45 | 172.4222 |

## Chart 3: Restaurants against mean orders, one point per cuisine

- Question it answers: do cuisines with more restaurants get fewer orders per restaurant, and why does North Indian rank low in the score although it leads on total orders?
- Chart type and rule: scatter plot, because the rule for showing the relationship between two numeric variables is a scatter plot.
- Axes: x axis is the number of restaurants (count); y axis is the mean monthly orders per restaurant (orders). Each point is one cuisine, labelled with its name.
- Baseline: both axes start at zero. In a scatter plot position, not length, carries the value, so a zero baseline is not required, but both variables are always positive and starting at zero keeps distances honest (lie factor 1) and avoids the impression of a stronger pattern than there is. The chart shows correlation only: it cannot show that adding restaurants causes lower orders per restaurant (cause unknown).
- Colour: the same hue coding as Chart 1: the three picks in blue, the other nine in grey, with every point labelled by name. Colour-blind friendly, no rainbow.
- Values (from outputs/part_b_cuisine_table.csv):

| Cuisine | Restaurants | Mean monthly orders per restaurant |
|---|---|---|
| North Indian | 192 | 508.3802 |
| Fast Food | 155 | 465.7677 |
| Biryani | 116 | 590.3534 |
| South Indian | 122 | 442.5410 |
| Chinese | 141 | 380.2979 |
| Pizza | 97 | 332.1134 |
| Mughlai | 75 | 332.2267 |
| Desserts | 96 | 219.3750 |
| Street Food | 72 | 282.4583 |
| Bakery | 70 | 242.1571 |
| Continental | 65 | 160.9846 |
| Healthy Bowls | 56 | 150.2679 |

## How the three charts sit on one dashboard

The dashboard uses a tiled layout: Chart 1 on the left (the decision), Chart 2 and Chart 3 stacked on the right, with no overlap, so every chart stays fully readable and none hides another. Chart 1 acts as the filter for the others: when the reader selects a cuisine bar, the same cuisine is highlighted in Chart 3. Chart 2 does not change, because the price-tier means are computed over all cuisines. The reader also gets one filter, a weight-set selector with four choices (base, demand, quality, headroom); it re-ranks Chart 1 and re-colours the picks in Charts 1 and 3, by recomputing the score from the z-score columns in outputs/part_c_scores.csv with the weights of the chosen set. Chart 2 is unaffected by this filter because it does not use the score.
