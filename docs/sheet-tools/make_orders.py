"""Make a messy, made-up tea-shop order file: 190 real orders plus 8 duplicated rows, mixed date formats and inconsistent product names."""
import csv, random
random.seed(7)
PRODUCTS = {"Earl Grey": 6.5, "Breakfast Blend": 5.5, "Sencha": 7.0, "Jasmine Pearls": 9.0, "Chamomile": 5.0,
            "Peppermint": 4.5, "Gift Box Small": 18.0, "Gift Box Large": 32.0}
SPELLINGS = {"Earl Grey": ["Earl Grey", "earl grey", "Earl grey "], "Jasmine Pearls": ["Jasmine Pearls", "jasmine pearls"],
             "Gift Box Small": ["Gift Box Small", "gift box - small"]}
MONTHS = [(3, "Mar"), (4, "Apr"), (5, "May")]
rows = []
for i in range(190):
    m, mname = MONTHS[min(2, int(i / 190 * 3 + random.random() * 0.2))]
    day = random.randint(1, 28)
    prod = random.choice(list(PRODUCTS)) if m != 5 or random.random() > 0.3 else random.choice(["Gift Box Small", "Gift Box Large"])
    name = random.choice(SPELLINGS.get(prod, [prod]))
    date = random.choice([f"2026-{m:02d}-{day:02d}", f"{mname} {day}", f"{m}/{day}/2026"])
    rows.append([f"T{1000 + i}", date, name, random.choice(["North", "South"]), random.randint(1, 4), PRODUCTS[prod]])
rows += random.sample(rows, 8)          # duplicated orders
random.shuffle(rows)
with open("tea_orders_raw.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["order_id", "date", "product", "region", "qty", "unit_price"]); w.writerows(rows)
print(len(rows), "rows written")
