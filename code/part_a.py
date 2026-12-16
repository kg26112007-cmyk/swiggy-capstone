import os
import sys
sys.path.insert(0, ".")

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1_CITIES = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad",
                "Chennai", "Kolkata", "Pune", "Ahmedabad"]


def clean_city(x):
    x = x.strip().lower()
    synonyms = {
        "bangalore": "Bengaluru",
        "new delhi": "Delhi",
        "bombay": "Mumbai",
        "calcutta": "Kolkata",
        "madras": "Chennai",
    }
    if x in synonyms:
        return synonyms[x]
    return x.title()


def clean_cuisine(x):
    x = x.strip().lower().replace("-", " ")
    if x == "fastfood":
        x = "fast food"
    return x.title()


def clean_chain(x):
    x = x.strip().lower()
    if x in ("yes", "y"):
        return 1
    return 0


def price_tier(p):
    if p < 300:
        return "Budget"
    if p < 600:
        return "Mid"
    if p < 1000:
        return "Premium"
    return "Luxe"


def run_part_a():
    """Apply the 7 pinned cleaning rules in order.
    Returns the cleaned Tier-1 table and a dict of results (in file order)."""
    results = {}

    # Rule 1: drop exact duplicates (keep the first)
    raw = load_csv("data/restaurants_raw.csv")
    df = drop_exact_duplicates(raw)
    results["raw_rows"] = len(raw)
    results["duplicate_rows"] = len(raw) - len(df)
    results["rows_after_dedupe"] = len(df)

    # Rule 2: count the defects BEFORE any replacement
    results["blank_rating"] = int(df["rating"].isna().sum())
    results["impossible_rating"] = int((df["rating"] > 5).sum())
    results["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    results["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    results["distinct_city_spellings_before"] = count_distinct(df["city"])
    results["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])

    # Rule 3: standardise the text columns
    df = df.copy()
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    results["distinct_city_after"] = count_distinct(df["city"])
    results["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # Rule 4: medians of VALID values (computed before replacing anything)
    median_rating = df.loc[df["rating"] <= 5, "rating"].median()
    median_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    median_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    results["median_valid_rating"] = median_rating
    results["median_valid_price"] = median_price
    results["median_valid_orders"] = median_orders
    df.loc[df["rating"] > 5, "rating"] = median_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_orders

    # Rule 5: fill blank ratings with the mean of the non-blank ratings
    mean_rating_observed = df["rating"].mean()
    results["mean_rating_observed"] = mean_rating_observed
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    # Rule 6: keep only the 8 Tier-1 cities
    is_tier1 = df["city"].isin(TIER1_CITIES)
    results["tier1_rows"] = int(is_tier1.sum())
    results["tier2_rows_excluded"] = int((~is_tier1).sum())
    df = df[is_tier1].copy()
    results["chain_restaurants"] = int(df["is_chain"].sum())

    # Rule 7: add the price tier
    df["price_tier"] = df["price_for_two"].map(price_tier)
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        results["tier_" + name] = int((df["price_tier"] == name).sum())

    results["total_monthly_orders"] = int(df["monthly_orders"].sum())
    results["mean_monthly_orders"] = df["monthly_orders"].mean()
    results["mean_rating_clean"] = df["rating"].mean()

    return df, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    clean_df, results = run_part_a()
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    print(open("outputs/part_a_results.txt").read())

    # Extra count for the data dictionary (kept out of the pinned results file):
    # de-duplicated rows whose is_chain is anything other than exactly Yes or No
    dedup = drop_exact_duplicates(load_csv("data/restaurants_raw.csv"))
    not_yes_no = int((~dedup["is_chain"].isin(["Yes", "No"])).sum())
    with open("outputs/part_a_extra.txt", "w") as f:
        f.write(f"is_chain_not_yes_no = {fmt(not_yes_no)}\n")
    print(open("outputs/part_a_extra.txt").read())
