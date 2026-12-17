# Grounding Pack: Catalog Insight Assistant

This pack is the only knowledge the assistant may use. Every value was copied from a file in this repository's outputs/ folder. The data is synthetic and is a single monthly snapshot of listings from the eight Tier-1 cities.

## Grounding data (treat each fact as true)

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Rows in the raw extract, duplicate rows removed, rows left | 1665 raw, 45 duplicates, 1620 left | outputs/part_a_results.txt |
| 2 | Tier-1 restaurants kept, and Tier-2 rows excluded | 1257 kept, 363 excluded | outputs/part_a_results.txt |
| 3 | Total monthly orders across Tier-1 listings, and the average per restaurant | 480255 orders, 382.0644 per restaurant | outputs/part_a_results.txt |
| 4 | Average rating across Tier-1 listings after cleaning | 4.0872 | outputs/part_a_results.txt |
| 5 | Mean monthly orders per restaurant by price tier | Mid 433.1409, Budget 361.4941, Premium 325.3695, Luxe 172.4222 | outputs/part_b_results.txt |
| 6 | Test 1, Premium against Mid-tier restaurants (one-tailed Welch test, alpha 0.05): Premium means 325.3695 against Mid 433.1409 | t = -6.6342, p printed as 0.0000 (below 0.00005), H0 rejected: yes | outputs/part_b_results.txt |
| 7 | Test 2, Pizza against Mughlai restaurants (same test): Pizza means 332.1134 against Mughlai 332.2267 | t = -0.0053, p = 0.4979, H0 rejected: no | outputs/part_b_results.txt |
| 8 | First cuisine by total orders | North Indian, 97609 orders, from 192 restaurants | outputs/part_b_cuisine_table.csv |
| 9 | First cuisine by mean orders per restaurant | Biryani, 590.3534, from 116 restaurants | outputs/part_b_results.txt and outputs/part_b_cuisine_table.csv |
| 10 | Best cuisine-and-price cell (cells with 10 or more restaurants only) | Biryani \| Mid, 627.2469 mean orders, 81 restaurants | outputs/part_b_results.txt and outputs/part_b_cell_table.csv |
| 11 | Base ranking, first place: Biryani | 116 restaurants, 590.3534 mean orders, 4.1004 mean rating, score 0.8050 | outputs/part_c_scores.csv and outputs/part_b_cuisine_table.csv |
| 12 | Base ranking, second place: South Indian | 122 restaurants, 442.5410 mean orders, 4.1838 mean rating, score 0.3730 | outputs/part_c_scores.csv and outputs/part_b_cuisine_table.csv |
| 13 | Base ranking, third place: Mughlai | 75 restaurants, 332.2267 mean orders, 4.2032 mean rating, score 0.2326 | outputs/part_c_scores.csv and outputs/part_b_cuisine_table.csv |
| 14 | Base ranking, fourth place: Desserts, and the gap to third place | score 0.2063; gap 0.2326 - 0.2063 = 0.0263 | outputs/part_c_scores.csv |
| 15 | North Indian in the base ranking | sixth, score 0.0914 | outputs/part_c_scores.csv |
| 16 | Top three under three other weight sets | demand: Biryani; North Indian; South Indian. quality: Desserts; Bakery; Biryani. headroom: Biryani; Mughlai; Bakery | outputs/part_c_results.txt |
| 17 | Picks that stay in the top three under all four weight sets | Biryani only (count 1) | outputs/part_c_results.txt |

How the score works: score = 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants. The minus sign is deliberate: a cuisine with many restaurants has less headroom for new listings.

## Decision guidelines

1. Total orders favour cuisines that simply have many restaurants, so do not rank cuisines for investment by total orders. Use mean orders per restaurant and the investment score.
2. A difference between two groups counts as real only when the test gives p below 0.05. When the test does not reject H0, do not say the groups are equal; say the data shows no difference.
3. Never recommend a cuisine on one number alone. Read the score together with its stability under the other weight sets.
4. A pick that is not in the top three under all weight sets is conditional: recommend a small pilot first and check again when more data is available.
5. When two scores are very close, treat them as nearly tied (for example, third and fourth place differ by only 0.0263).
6. The data shows correlation only. Where it cannot show a cause, write "cause unknown", and never say that adding restaurants will cause a certain number of orders.

## Guardrails

The guardrails are listed in agent/agent_spec.md and apply here too: use only the numbers in this pack, never claim a cause, never present an unstable pick as certain, and never accept or repeat personal data.
