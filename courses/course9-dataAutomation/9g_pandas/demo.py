"""9g demo: Harbor Bikes' price list as a DataFrame.

Run it from this folder:  py demo.py
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent

df = pd.read_csv(HERE / "bikes.csv")
print(df)

print()
print("--- 1. columns")
print("highest price:", df["price"].max(), " mean weight:", round(df["weight"].mean(), 2))
df["per_kg"] = (df["price"] / df["weight"]).round(2)
print(df[["model", "per_kg"]].head(3))

print()
print("--- 2. rows")
print(df[df["price"] > 1800][["model", "price"]])
print(df.sort_values(["price", "model"], ascending=[False, True])["model"].head(3).to_list())

print()
print("--- 3. groups")
print(df["kind"].value_counts().to_dict())
means = df.groupby("kind")["price"].mean()
print(means)
print("cheapest kind:", means.idxmin(), " dearest kind:", means.idxmax())

print()
print("--- 4. back to normal Python")
table = means.reset_index()
print(table)
print(list(zip(table["kind"], table["price"])))
lightest = df.sort_values(["weight", "model"]).groupby("year").first()
print(lightest["model"].to_dict())
