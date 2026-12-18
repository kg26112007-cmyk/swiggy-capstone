# Swiggy Restaurant Catalog Decision Pack

Capstone project for Business Analytics with Gen and Agentic AI. The question: which cuisines and price tiers drive orders across the Tier-1 cities, and which three cuisines deserve more catalog investment. The data is synthetic and comes from generate_data.py; nothing here reflects Swiggy's real records.

Status: all four Parts (A, B, C and D) are complete.

## How to run (always from the repository root)

    pip install -r requirements.txt
    python3 generate_data.py
    python3 code/fingerprint.py
    python3 code/part_a.py
    python3 code/part_b.py
    python3 code/part_c.py

generate_data.py writes data/restaurants_raw.csv (the data/ folder is not committed). fingerprint.py writes outputs/fingerprint.txt. part_a.py writes outputs/part_a_results.txt and outputs/part_a_extra.txt. part_b.py imports the cleaning steps from part_a.py and writes the Part B tables and outputs/part_b_results.txt. part_c.py imports the cuisine table from part_b.py and writes outputs/part_c_scores.csv and outputs/part_c_results.txt. Part D has no scripts: it is written documents and two recorded chat runs.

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

## Part B: method

Part B groups the cleaned Tier-1 table by cuisine, by price tier and by a combined cuisine-and-price cell (one column at a time, as pinned). Cells with fewer than 10 restaurants are dropped because their averages are too unreliable. Two claims are tested with the Welch two-sample test (unequal variances, one-tailed, alpha = 0.05): Premium against Mid-tier restaurants, and Pizza against Mughlai restaurants. The results and the plain-language reading are in outputs/part_b_results.txt and docs/part_b_findings.md.

## Part C: method

Part C scores the 12 cuisines from the full-precision cuisine table. Mean orders, mean rating and restaurant count are each turned into a z-score (value minus the column mean, divided by the column standard deviation) so that the three columns are on the same scale. The score is 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants; the minus sign is deliberate, because a cuisine that already has many restaurants has less headroom. The top three are the picks. The ranking is then recomputed under three other weight sets (demand, quality, headroom), and a pick is called stable when it stays in the top three under all of them. The results and the recommendation are in outputs/part_c_results.txt and docs/part_c_findings.md.

## Part D: method

Part D wraps the numbers of Parts A to C in an AI-assisted insight assistant. agent/agent_spec.md specifies the assistant (name, description, system instructions, knowledge, tools, autonomy level and guardrails), and agent/grounding_pack.md holds the facts it may use, each copied from a file in outputs/, plus the decision guidelines. I ran two chats with a free-tier assistant: agent/baseline_run.md (no specification, no pack) and agent/run_1.md (specification and pack pasted first), both verbatim. agent/verification_log.md checks nine claims from the guided reply against my own output files, lists the defects found, and compares the two runs. docs/chart_spec.md specifies three charts and one dashboard in words and tables (no images), and docs/executive_memo.md is the memo of at most 300 words for the category lead.

## Files

- outputs/fingerprint.txt: the three fingerprint lines
- outputs/part_a_results.txt: the 25 Part A keys
- outputs/part_a_extra.txt: is_chain_not_yes_no, the count of de-duplicated rows whose is_chain is not exactly Yes or No (used in the data dictionary)
- outputs/part_b_cuisine_table.csv, outputs/part_b_tier_table.csv, outputs/part_b_cell_table.csv: the three Part B tables
- outputs/part_b_results.txt: the 24 Part B keys (table leaders and the two tests)
- outputs/part_c_scores.csv: z-scores and score for the 12 cuisines, best first
- outputs/part_c_results.txt: the 11 Part C keys (three picks, three alternative top threes, stability)
- docs/kpi_tree.md: KPI tree with North Star, influencing metrics, guardrails and owners
- docs/data_dictionary.md: one row for each of the 9 columns, with data-quality risks and counts
- docs/part_b_findings.md: answers (a) to (e) for Part B
- docs/part_c_findings.md: the recommendation, stability of the picks, and caveats
- docs/chart_spec.md: three chart specifications and the dashboard paragraph
- docs/executive_memo.md: the executive memo
- agent/agent_spec.md, agent/grounding_pack.md: the assistant specification and its grounding pack
- agent/baseline_run.md, agent/run_1.md: the two chat runs, verbatim
- agent/verification_log.md: the check of the guided reply against my outputs

## AI help

I used an AI assistant (Claude) as a step-by-step guide. It helped draft code/part_a.py, code/fingerprint.py, code/part_b.py and code/part_c.py, and first drafts of the files in docs/ and agent/. I ran every script on a fresh clone, checked every number against the files in outputs/, and I can explain every line I submitted. The two runs in Part D (agent/baseline_run.md and agent/run_1.md) were done with ChatGPT on its free tier.
