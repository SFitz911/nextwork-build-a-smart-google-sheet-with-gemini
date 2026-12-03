"""A made-up June batch (40 orders, same messy formats) to test refreshing every tab."""
import csv, random
random.seed(11)
P = {"Earl Grey": 6.5, "Sencha": 7.0, "Peppermint": 4.5, "Gift Box Large": 32.0, "iced peach": 5.5}
out = []
for i in range(40):
    d = random.randint(1, 28); prod = random.choice(list(P))
    date = random.choice([f"2026-06-{d:02d}", f"Jun {d}", f"6/{d}/2026"])
    out.append([f"T{2000 + i}", date, prod, random.choice(["North", "South"]), random.randint(1, 3), P[prod]])
with open("tea_orders_june.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["order_id", "date", "product", "region", "qty", "unit_price"]); w.writerows(out)
print(len(out), "June rows (includes a new product, 'iced peach', that no category rule covers)")
