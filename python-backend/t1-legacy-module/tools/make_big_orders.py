"""Make a large orders file for the memory measurement.

    python tools/make_big_orders.py 1000000 data/orders_big.csv

Do not commit the output (add it to .gitignore). It is about 70 MB at a million rows.
"""
import csv
import random
import sys

PRODUCTS = [
    ("Masala chai 250g", "food", 145), ("Basmati rice 5kg", "food", 620), ("Mustard oil 1L", "food", 189),
    ("A4 paper ream", "stationery", 310), ("Gel pen box", "stationery", 120), ("Spiral notebook", "stationery", 65),
    ("USB-C cable", "electronics", 249), ("Power bank 10000mAh", "electronics", 1199),
    ("LED bulb 9W", "electronics", 99), ("Printing service", "services", 2), ("Lamination", "services", 30),
]


def main() -> None:
    rows = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    path = sys.argv[2] if len(sys.argv) > 2 else "data/orders_big.csv"
    rnd = random.Random(7)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["order_id", "order_date", "customer_id", "product", "category", "unit_price", "quantity", "payment_mode"])
        for i in range(rows):
            name, cat, price = rnd.choice(PRODUCTS)
            w.writerow([f"Z{i // 2:07d}", f"2026-{rnd.randint(1, 12):02d}-{rnd.randint(1, 28):02d}",
                        f"C{rnd.randint(1, 20000):05d}", name, cat, price, rnd.choice([1, 1, 2, 3, 12]),
                        rnd.choice(["UPI", "CASH", "CARD"])])
    print(f"wrote {rows} rows to {path}")


if __name__ == "__main__":
    main()
