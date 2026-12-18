# Executive Memo: Which Cuisines Deserve More Catalog Investment

To: Category Lead, Swiggy
From: Junior analyst, category team
Date: 18 December 2026

## Problem

The catalog team needs a defensible answer on which three cuisines deserve more catalog investment. Total orders point to North Indian (97609 orders), but it also has the most restaurants, 192, so total orders favour crowded cuisines.

## Challenge

Two things make the answer hard. First, the extract was unreliable: of 1665 raw rows, 45 were duplicates, and cities and cuisines were spelled 24 and 21 different ways against 12 each after cleaning, leaving 1257 Tier-1 restaurants. Second, any ranking depends on its weights, so I re-ran my score under three other weight sets. A test also rejected the claim that premium restaurants lead on volume: Premium averages 325.3695 monthly orders per restaurant against 433.1409 for Mid-tier (p below 0.05).

## Resolution

I recommend Biryani, South Indian and Mughlai. Biryani has 590.3534 mean orders per restaurant and a score of 0.8050, and stays in the top three under all four weight sets. South Indian (0.3730) and Mughlai (0.2326) each drop out under some weights, so treat them as pilots; Desserts is fourth at 0.2063, only 0.0263 behind Mughlai. The caveat that could change this: the data is one synthetic month, and why Biryani receives more orders is cause unknown, so adding restaurants may not raise its average.

Next step: the Category Manager (Restaurant Catalog) starts Biryani expansion and the two pilots, and re-runs this ranking on the next month's data, by 29 January 2027.
