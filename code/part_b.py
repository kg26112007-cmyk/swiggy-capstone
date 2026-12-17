import os
import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import welch_test, fmt
from part_a import run_part_a


def build_tables(df):
    """Build the cuisine, price-tier and cuisine-and-price cell tables."""
    cuisine_table = pd.DataFrame({
        "restaurants": df.groupby("cuisine")["restaurant_id"].count(),
        "total_orders": df.groupby("cuisine")["monthly_orders"].sum(),
        "mean_orders": df.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": df.groupby("cuisine")["rating"].mean(),
    })
    cuisine_table = cuisine_table.sort_values(by="total_orders", ascending=False)

    tier_table = pd.DataFrame({
        "restaurants": df.groupby("price_tier")["restaurant_id"].count(),
        "total_orders": df.groupby("price_tier")["monthly_orders"].sum(),
        "mean_orders": df.groupby("price_tier")["monthly_orders"].mean(),
    })
    tier_table = tier_table.sort_values(by="mean_orders", ascending=False)

    df = df.copy()
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    cell_table = pd.DataFrame({
        "restaurants": df.groupby("cell")["restaurant_id"].count(),
        "mean_orders": df.groupby("cell")["monthly_orders"].mean(),
    })
    cell_table = cell_table[cell_table["restaurants"] >= 10]
    cell_table = cell_table.sort_values(by="mean_orders", ascending=False)

    return cuisine_table, tier_table, cell_table


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, _ = run_part_a()
    cuisine_table, tier_table, cell_table = build_tables(df)

    # B.1: the three tables
    cuisine_table.to_csv("outputs/part_b_cuisine_table.csv",
                         index_label="cuisine", float_format="%.4f")
    tier_table.to_csv("outputs/part_b_tier_table.csv",
                      index_label="price_tier", float_format="%.4f")
    cell_table.to_csv("outputs/part_b_cell_table.csv",
                      index_label="cell", float_format="%.4f")

    results = {}
    results["top_cuisine_by_total_orders"] = cuisine_table.index[0]
    results["top_cuisine_total_orders"] = int(cuisine_table["total_orders"].iloc[0])
    by_mean = cuisine_table.sort_values(by="mean_orders", ascending=False)
    results["top_cuisine_by_mean_orders"] = by_mean.index[0]
    results["top_cuisine_mean_orders"] = by_mean["mean_orders"].iloc[0]
    results["top_price_tier_by_mean_orders"] = tier_table.index[0]
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        results["mean_orders_" + name] = tier_table.loc[name, "mean_orders"]
    results["cells_with_10_or_more"] = len(cell_table)
    results["best_cell"] = cell_table.index[0]
    results["best_cell_mean_orders"] = cell_table["mean_orders"].iloc[0]

    # B.2: two claims, tested with the Welch test (one-tailed, alpha = 0.05)
    def add_test(label, a, b):
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        results[label + "_mean_a"] = mean_a
        results[label + "_mean_b"] = mean_b
        results[label + "_t"] = t
        results[label + "_df"] = dof
        results[label + "_p_one_tail"] = p
        results[label + "_reject_h0"] = bool(p < 0.05)

    premium = df.loc[df["price_tier"] == "Premium", "monthly_orders"]
    mid = df.loc[df["price_tier"] == "Mid", "monthly_orders"]
    pizza = df.loc[df["cuisine"] == "Pizza", "monthly_orders"]
    mughlai = df.loc[df["cuisine"] == "Mughlai", "monthly_orders"]
    add_test("test1", premium, mid)
    add_test("test2", pizza, mughlai)

    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    print(open("outputs/part_b_results.txt").read())
