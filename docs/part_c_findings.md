# Part C Findings: Recommendation for the Category Lead

All numbers come from outputs/part_c_scores.csv, outputs/part_c_results.txt and outputs/part_b_cuisine_table.csv. The score is 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants, so a cuisine with many restaurants is penalised because it has less headroom.

## (a) The three cuisines I recommend for more catalog investment

| Rank | Cuisine | Restaurants | Mean orders per restaurant | Mean rating | Score |
|---|---|---|---|---|---|
| 1 | Biryani | 116 | 590.3534 | 4.1004 | 0.8050 |
| 2 | South Indian | 122 | 442.5410 | 4.1838 | 0.3730 |
| 3 | Mughlai | 75 | 332.2267 | 4.2032 | 0.2326 |

North Indian is first by total orders (Part B) but ranks sixth here with a score of 0.0914, because it already has the most restaurants (192), which the score treats as less headroom.

## (b) How stable are the picks?

The top three under the three other weight sets are: demand (Biryani; North Indian; South Indian), quality (Desserts; Bakery; Biryani) and headroom (Biryani; Mughlai; Bakery).

- Biryani is stable: it is in the base top three and in the top three of all three alternative sets (count_stable_in_all_four = 1).
- South Indian is not stable: it stays in the top three under the demand set only, and drops out under the quality and headroom sets.
- Mughlai is not stable: it stays in the top three under the headroom set only, and drops out under the demand and quality sets.

I would treat Biryani as a firm pick and the other two as conditional. Before committing a large budget to South Indian or Mughlai, I would ask the category lead which weights match the business priority (demand, quality or headroom), start with a small pilot for those two cuisines, and re-check the ranking when another month of data is available.

## (c) The gap between the third and fourth cuisine

Mughlai (0.2326) is third and Desserts (0.2063) is fourth, a gap of 0.2326 - 0.2063 = 0.0263. This gap is small compared with the 0.8050 - 0.3730 = 0.4320 gap between first and second place, so the third place is close to a tie and could change with a small change in the weights.

## (d) Caveat and limitation

Caveat (correlation, not causation): the score ranks cuisines using averages that were observed, so it does not show that adding more Biryani restaurants would give each new restaurant 590.3534 orders; the high average could come from other factors, such as which price tiers its restaurants sit in, and new listings could split the same demand. Biryani also wins mainly on orders, not on rating (its z_mean_rating is -0.0978).

Limitation: the data is a single monthly snapshot of listings, so it cannot show trends, seasonality or what happens after a restaurant is added.
