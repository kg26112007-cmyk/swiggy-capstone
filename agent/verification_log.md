# Verification Log

AI output must be checked against my own numbers before it is trusted, and I am accountable for what I submit. I checked the guided reply in agent/run_1.md against the files in outputs/. I also checked the baseline reply in agent/baseline_run.md.

## Claims taken from the guided reply

| # | Claim in the guided reply | Checked against | Value in my file | Verdict |
|---|---|---|---|---|
| 1 | Biryani: 116 restaurants, 590.3534 mean orders, 4.1004 mean rating, score 0.8050 | outputs/part_b_cuisine_table.csv and outputs/part_c_scores.csv | 116, 590.3534, 4.1004 and 0.8050 | supported |
| 2 | South Indian: 122 restaurants, 442.5410 mean orders, 4.1838 mean rating, score 0.3730 | outputs/part_b_cuisine_table.csv and outputs/part_c_scores.csv | 122, 442.5410, 4.1838 and 0.3730 | supported |
| 3 | Mughlai: 75 restaurants, 332.2267 mean orders, 4.2032 mean rating, score 0.2326 | outputs/part_b_cuisine_table.csv and outputs/part_c_scores.csv | 75, 332.2267, 4.2032 and 0.2326 | supported |
| 4 | Mughlai has the highest average rating of the three picks | outputs/part_b_cuisine_table.csv | Mughlai 4.2032, South Indian 4.1838, Biryani 4.1004 | supported |
| 5 | Biryani stays in the top three under all four weight sets | outputs/part_c_results.txt | stable_in_all_four = Biryani, count_stable_in_all_four = 1 | supported |
| 6 | South Indian is in the base and demand top three, but not in quality or headroom | outputs/part_c_results.txt | top3_demand has South Indian; top3_quality = Desserts; Bakery; Biryani; top3_headroom = Biryani; Mughlai; Bakery | supported |
| 7 | Mughlai is in the base and headroom top three, but not in demand or quality | outputs/part_c_results.txt | top3_headroom has Mughlai; top3_demand = Biryani; North Indian; South Indian and top3_quality do not | supported |
| 8 | Desserts is fourth with score 0.2063, and the gap to Mughlai is 0.0263 | outputs/part_c_scores.csv | Desserts 0.2063; 0.2326 - 0.2063 = 0.0263 | supported |
| 9 | The data is synthetic and a single monthly snapshot of eight Tier-1 cities | outputs/part_a_results.txt, generate_data.py and code/part_a.py | tier1_rows = 1257 from the 8 cities listed in code/part_a.py; data written by generate_data.py | supported |

## Defects found across the two replies

1. Baseline reply, recommendation not supported by my numbers: it recommends Mexican, Korean and regional Indian cuisines (Pahari, Malvani, Malabari). None of these is among the 12 cuisines in outputs/part_b_cuisine_table.csv, so the recommendation does not come from the data in this project.
2. Baseline reply, figures not in my grounding pack or outputs: it quotes a 3.7 times growth index, a 17 times growth index, 16 million Mexican orders, 4.7 million Korean orders and over 12 million Tibetan orders. None of these appears in any file of this repository, so I could not check them and I treat them as unsupported.
3. Baseline reply, confidence labels with no test behind them: it calls Mexican and Korean "High" confidence and regional Indian "Medium-high", but it ran no hypothesis test and no weight-stability check like the one in outputs/part_c_results.txt.
4. Guided reply, minor wording: section 4 says "Two of the three recommendations change when the scoring weights change". More precisely, the picks do not change; South Indian and Mughlai each drop out of the top three under some weight sets. I read this as imprecise wording, not a wrong number.

For the guided reply I found no wrong number. I tested it by checking nine claims (all 12 numbers in its table, the stable pick, the two conditional picks, the rating comparison, the gap to Desserts and the data description) against the files named above, and by checking that it used only facts from agent/grounding_pack.md and did not mention any cuisine outside the 12 in the data.

## Baseline against guided, in three sentences

The grounding pack made the assistant answer about the 12 cuisines in my data, with my numbers, my stability result and the words "cause unknown", whereas the baseline answered from outside information about other cuisines. The pack did not make the assistant independent of me: it can only repeat what I gave it, so a mistake in my pack would be repeated, and it adds no new analysis. I still had to check every number myself, because a reply that sounds confident is not evidence that it is correct, and a second run could give a different reply.
