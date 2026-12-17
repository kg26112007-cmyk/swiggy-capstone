import os
import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt
from part_a import run_part_a
from part_b import build_tables

BASE_WEIGHTS = (0.50, 0.30, -0.20)

ALT_WEIGHT_SETS = {
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}


def zscore(series):
    """z = (value - mean) / std, using pandas mean() and std() as they are."""
    return (series - series.mean()) / series.std()


def build_z_table(cuisine_table):
    """Standardise the three columns across the 12 cuisines."""
    z = pd.DataFrame(index=cuisine_table.index)
    z["z_mean_orders"] = zscore(cuisine_table["mean_orders"])
    z["z_mean_rating"] = zscore(cuisine_table["mean_rating"])
    z["z_restaurants"] = zscore(cuisine_table["restaurants"])
    return z


def weighted_score(z, weights):
    w_orders, w_rating, w_restaurants = weights
    return (w_orders * z["z_mean_orders"]
            + w_rating * z["z_mean_rating"]
            + w_restaurants * z["z_restaurants"])


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, _ = run_part_a()
    cuisine_table, _, _ = build_tables(df)

    # C.1: the investment score (minus sign on restaurants is deliberate)
    z = build_z_table(cuisine_table)
    z["score"] = weighted_score(z, BASE_WEIGHTS)
    z = z.sort_values(by="score", ascending=False)
    z.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    # C.2: how stable are the picks under three other weight sets?
    base_top3 = list(z.index[:3])
    alt_top3 = {}
    for name, weights in ALT_WEIGHT_SETS.items():
        alt_score = weighted_score(z, weights).sort_values(ascending=False)
        alt_top3[name] = list(alt_score.index[:3])

    stable = []
    for cuisine in base_top3:
        if all(cuisine in alt_top3[name] for name in alt_top3):
            stable.append(cuisine)

    results = {}
    results["pick_1"] = base_top3[0]
    results["pick_2"] = base_top3[1]
    results["pick_3"] = base_top3[2]
    results["pick_1_score"] = z["score"].iloc[0]
    results["pick_2_score"] = z["score"].iloc[1]
    results["pick_3_score"] = z["score"].iloc[2]
    results["top3_demand"] = "; ".join(alt_top3["demand"])
    results["top3_quality"] = "; ".join(alt_top3["quality"])
    results["top3_headroom"] = "; ".join(alt_top3["headroom"])
    results["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    results["count_stable_in_all_four"] = len(stable)

    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    print(open("outputs/part_c_results.txt").read())
