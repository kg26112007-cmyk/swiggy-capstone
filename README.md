# Swiggy Restaurant Catalog Decision Pack

Capstone project for Business Analytics with Gen and Agentic AI. The question: which cuisines and price tiers drive orders across the Tier-1 cities, and which three cuisines deserve more catalog investment. The data is synthetic and comes from generate_data.py; nothing here reflects Swiggy's real records.

Status: Part A is complete. Parts B, C and D will be added to this README as they are finished.

## How to run (always from the repository root)

    pip install -r requirements.txt
    python3 generate_data.py
    python3 code/fingerprint.py
    python3 code/part_a.py

generate_data.py writes data/restaurants_raw.csv (the data/ folder is not committed). fingerprint.py writes outputs/fingerprint.txt. part_a.py writes outputs/part_a_results.txt and outputs/part_a_extra.txt.

## Fingerprint

    restaurants_raw.csv rows = 1665
    sum of monthly_orders = 538485
    sum of price_for_two = 800700

## Part A: cleaning rules and why each is reasonable

The rules are applied in the order the brief pins, because a different order gives different medians and means.

1. Drop exact duplicates (keep the first): a duplicate row is the same restaurant listed twice, so keeping it would count its orders twice; this differs from a blank, where the restaurant is real but one fact is missing.
2. Count the defects before any replacement: the reported counts then describe the raw data, not the cleaned data.
3. Standardise city, cuisine and is_chain: one city or cuisine written in several ways would be split into separate groups and each group would look smaller than it is.
4. Replace impossible values (rating above 5, price_for_two above INR 3000, negative monthly_orders) with the median of the valid values: these are typing errors, and the median is not pulled by extreme values. The three medians were computed on the de-duplicated table, from valid values only, before anything was replaced.
5. Fill blank ratings with the mean of the non-blank ratings: the restaurant and its orders are real, so we keep the row instead of deleting it. This mean was computed after step 4 and before filling, so filling does not change it.
6. Keep only the eight Tier-1 cities: the decision is about Tier-1 cities, and Tier-2 markets would mix in different demand. This step comes after the medians and the mean, so those used all cities, as the brief pins.
7. Add price_tier (Budget below 300, Mid 300 to 599, Premium 600 to 999, Luxe 1000 or more, in INR): grouping prices into tiers lets us compare price levels in Part B.

## Files

- outputs/fingerprint.txt: the three fingerprint lines
- outputs/part_a_results.txt: the 25 Part A keys
- outputs/part_a_extra.txt: is_chain_not_yes_no, the count of de-duplicated rows whose is_chain is not exactly Yes or No (used in the data dictionary)
- docs/kpi_tree.md: KPI tree with North Star, influencing metrics, guardrails and owners
- docs/data_dictionary.md: one row for each of the 9 columns, with data-quality risks and counts

## AI help

I used an AI assistant (Claude) as a step-by-step guide. It helped draft code/part_a.py and code/fingerprint.py, and the first drafts of docs/kpi_tree.md and docs/data_dictionary.md. I ran every script on a fresh clone, checked every number against the files in outputs/, and I can explain every line I submitted.
