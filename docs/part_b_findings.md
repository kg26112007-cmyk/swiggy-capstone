# Part B Findings: Where the Orders Are

All numbers come from outputs/part_b_results.txt and the three tables in outputs/part_b_cuisine_table.csv, outputs/part_b_tier_table.csv and outputs/part_b_cell_table.csv.

## (a) Total orders versus orders per restaurant

North Indian is first by total orders, with 97609 orders. Biryani is first by mean orders per restaurant, with 590.3534. The two differ because a total depends on how many restaurants a cuisine has: North Indian has 192 restaurants (97609 / 192 = 508.3802 orders each), while Biryani has only 116 restaurants but each gets more orders (68481 / 116 = 590.3534).

## (b) Price tier and cuisine-and-price cell

The Mid tier leads, with 433.1409 mean orders per restaurant, ahead of Budget (361.4941), Premium (325.3695) and Luxe (172.4222). The best cuisine-and-price cell is Biryani | Mid, with 627.2469 mean orders from 81 restaurants. Only 26 cells have 10 or more restaurants, so cells with fewer restaurants are not shown because their averages would be too unreliable.

## (c) Test 1: "premium restaurants are where the volume is"

- H0: the mean monthly orders of Premium restaurants is greater than or equal to that of Mid-tier restaurants.
- H1: Premium restaurants receive fewer orders on average than Mid-tier ones.
- Significance level: alpha = 0.05 (one-tailed Welch test).
- Result: Premium mean 325.3695 against Mid mean 433.1409, a gap of 433.1409 - 325.3695 = 107.7714 orders; t = -6.6342, df = 414.6393, p_one_tail = 0.0000 (it prints as 0.0000, so p is below 0.00005).
- Decision: p is far below 0.05, so I reject H0. The data supports the view that Premium restaurants get fewer orders than Mid-tier ones, and the claim that premium is where the volume is is not supported.
- A Type I error would mean rejecting H0 when it is actually true: here, concluding that Premium restaurants get fewer orders than Mid-tier ones when they do not, so the category team might wrongly stop onboarding or promoting premium restaurants.

## (d) Test 2: "Pizza and Mughlai are equally popular"

- Result: Pizza mean 332.1134 against Mughlai mean 332.2267, a gap of 332.2267 - 332.1134 = 0.1133 orders; t = -0.0053, df = 159.8311, p_one_tail = 0.4979.
- Decision: p is far above 0.05, so I fail to reject H0.
- Failing to reject H0 is not proof that Pizza does at least as well as Mughlai, because a test can only show evidence against H0; with 97 Pizza and 75 Mughlai restaurants, a real gap could be too small for this data to detect. It is also not proof that the two cuisines are equal, because the test is one-tailed and only looks for Pizza being lower, so it says nothing about whether the two means are exactly the same.
- A Type II error would mean failing to reject H0 when H1 is true: here, treating Pizza and Mughlai as equally popular when Pizza really gets fewer orders, so the category team might invest in both equally and miss that Pizza is weaker.

## (e) Correlation, not causation

A lurking variable is cuisine mix: the Premium tier contains low-demand cuisines such as Healthy Bowls | Premium (171.6061 mean orders) and Continental | Premium (151.9524), so cuisine could explain the lower Premium average instead of price itself, and this data shows correlation, not causation.
