"""Clean the raw orders and build what the sheet tabs would hold: Clean, Category, Analysis (3 charts), Summary, and the check numbers."""
import re, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
MON = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6}
def to_date(s):
    s = s.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s): return pd.Timestamp(s)
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s): return pd.Timestamp(int(m[3]), int(m[1]), int(m[2]))
    if m := re.fullmatch(r"([A-Z][a-z]{2}) (\d{1,2})", s): return pd.Timestamp(2026, MON[m[1]], int(m[2]))
    raise ValueError(s)
def canon(name): return re.sub(r"\s*-\s*", " ", name).strip().title()
KNOWN = {"earl grey", "breakfast blend", "sencha", "jasmine pearls", "chamomile", "peppermint", "gift box small", "gift box large"}
def category(p):
    p = p.lower()
    return "Unsorted" if p not in KNOWN else "Gift" if "gift" in p else "Green" if p in ("sencha", "jasmine pearls") else "Herbal" if p in ("chamomile", "peppermint") else "Black"
import os, sys
raw = pd.read_csv("tea_orders_raw.csv")
if "--with-june" in sys.argv: raw = pd.concat([raw, pd.read_csv("tea_orders_june.csv")], ignore_index=True)
df = raw.drop_duplicates("order_id").copy()
df["date"] = df["date"].map(to_date); df["product"] = df["product"].map(canon)
df["sales"] = df["qty"] * df["unit_price"]; df["category"] = df["product"].map(category)
df["month"] = df["date"].dt.to_period("M").astype(str)
SUF = "-with-june" if "--with-june" in sys.argv else ""
df.sort_values("date").to_csv(f"tea_orders_clean{SUF}.csv", index=False)
by_month = df.pivot_table(index="month", columns="region", values="sales", aggfunc="sum")
by_cat = df.pivot_table(index="month", columns="category", values="sales", aggfunc="sum").fillna(0)
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
by_month.plot.bar(ax=ax[0], title="Sales by month and region"); by_cat.plot.bar(stacked=True, ax=ax[1], title="Sales by category")
df.groupby("product")["sales"].sum().sort_values().plot.barh(ax=ax[2], title="Sales by product")
plt.tight_layout(); plt.savefig(f"analysis{SUF}.png", dpi=80)
L = [f"raw rows {len(raw)}, duplicates removed {len(raw) - len(df)}, clean orders {len(df)}",
     f"product names: {sorted(raw['product'].unique().tolist())} -> {sorted(df['product'].unique().tolist())}",
     f"dates parsed: {df['date'].min().date()} .. {df['date'].max().date()}",
     "sales by month/region:\n" + by_month.round(2).to_string(),
     "sales by month/category:\n" + by_cat.round(2).to_string(),
     f"total sales {df['sales'].sum():.2f}; Mar->May growth {(by_month.sum(axis=1).loc["2026-05"] / by_month.sum(axis=1).loc["2026-03"] - 1) * 100:.1f}%"]
open(f"report{SUF}.txt", "w").write("\n\n".join(L) + "\n"); print("\n\n".join(L))
