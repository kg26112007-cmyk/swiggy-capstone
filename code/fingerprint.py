import os
import sys
sys.path.insert(0, ".")

from helpers import load_csv

if __name__ == "__main__":
    df = load_csv("data/restaurants_raw.csv")
    lines = [
        f"restaurants_raw.csv rows = {len(df)}",
        f"sum of monthly_orders = {int(df['monthly_orders'].sum())}",
        f"sum of price_for_two = {int(df['price_for_two'].sum())}",
    ]
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
