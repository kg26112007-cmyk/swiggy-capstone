# KPI Tree: Swiggy Restaurant Catalog (Tier-1 cities)

All values come from outputs/part_a_results.txt. The data is synthetic and is a single monthly snapshot of listings.

## North Star

| Metric | Column | Value | Owner |
|---|---|---|---|
| Monthly orders across Tier-1 listings | total_monthly_orders | 480255 | Head of Category (Category Lead) |

## How the North Star is built

North Star = number of listed restaurants x average orders per restaurant
= tier1_rows x mean_monthly_orders
= 1257 x 382.0644 = 480254.9508, which is 480255 after rounding.

The two factors are printed to 4 decimals, so the only difference from the North Star is rounding (0.0492 orders).

## Influencing metrics

| Metric | Formula or column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Listed Tier-1 restaurants | tier1_rows | 1257 | Each extra listing adds its own orders, so more listings raise total orders if the average per listing holds. | Restaurant Onboarding Lead |
| Average monthly orders per restaurant | mean_monthly_orders | 382.0644 | If each listing receives more orders, total orders rise even when the number of listings stays the same. | Customer Growth Manager |
| Price-tier mix of listings | tier_Budget, tier_Mid, tier_Premium, tier_Luxe | 427, 582, 203, 45 (sum 1257) | The mix decides which kinds of restaurants make up the catalog; if tiers differ in average orders, changing the mix moves mean_monthly_orders (Part B tests this). | Category Manager (Restaurant Catalog) |

## Guardrails

These must not be harmed while the North Star is pushed.

| Guardrail | Formula or column | Current value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Average rating | mean_rating_clean | 4.0872 | Adding listings quickly can bring in restaurants with weaker service, which pulls the average rating down. | Restaurant Quality Manager |
| Chain share | chain_restaurants / tier1_rows = 245 / 1257 | 0.1949 | Onboarding in bulk is easiest with chains, so the catalog could tilt towards chains and crowd out independent restaurants. | Chain Partnerships Manager |
| Blank-rating share | blank_rating / rows_after_dedupe = 109 / 1620 | 0.0673 | New listings arrive without ratings, so fast onboarding raises the share of blanks and weakens the data used for decisions. | Catalog Data Quality Lead |

The blank-rating share is taken over all de-duplicated rows of all cities (1620 rows), as the brief requires.

## What kind of tree is this?

This tree is descriptive: it shows what happened in one monthly snapshot of Tier-1 listings. Part C adds a prescriptive step, a score that ranks the twelve cuisines and a recommendation of the three that deserve more catalog investment.
