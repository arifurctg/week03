import shop_utils

orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},
    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},
    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]},
]

taka = "\u09f3"  # ৳

total_sales = 0
total_delivery = 0
product_sales = {}   # {প্রোডাক্ট: {"qty": x, "amount": y}}
district_sales = {}  # {জেলা: টাকা}
customer_spent = {}  # {কাস্টমার: টাকা}
districts = set()    # আলাদা জেলা
order_parts = []

for order in orders:
    product_total = shop_utils.order_total(order)
    delivery = shop_utils.delivery_charge(order["district"])
    grand = product_total + delivery
    total_sales += product_total
    total_delivery += delivery
    order_parts.append(f"#{order['id']} → {taka}{grand:,}")

    # nested loop: dict-এর ভেতরের list ঘুরে দেখা
    for item in order["items"]:
        name = item["name"]
        if name not in product_sales:
            product_sales[name] = {"qty": 0, "amount": 0}
        product_sales[name]["qty"] += item["qty"]
        product_sales[name]["amount"] += item["price"] * item["qty"]

    district_sales[order["district"]] = district_sales.get(order["district"], 0) + product_total
    customer_spent[order["customer"]] = customer_spent.get(order["customer"], 0) + product_total
    districts.add(order["district"])

grand_total = total_sales + total_delivery

# ১) প্রতিটা অর্ডারের মোট — এক লাইনে
print("অর্ডারের মোট: " + " | ".join(order_parts))

# ২) সারসংক্ষেপ — এক লাইনে
print(f"মোট বিক্রি {taka}{total_sales:,} + ডেলিভারি {taka}{total_delivery:,} = মোট আদায় {taka}{grand_total:,}")

# ৩) প্রোডাক্ট রিপোর্ট — বেশি টাকা থেকে কম টাকার দিকে, এক লাইনে
sorted_products = sorted(product_sales.items(), key=lambda x: x[1]["amount"], reverse=True)
product_line = " | ".join(
    f"{name} {info['qty']}টা ({taka}{info['amount']:,})"
    for name, info in sorted_products
)
print(product_line)

# ৪) জেলা অনুযায়ী বিক্রি + সেরা জেলা — এক লাইনে
sorted_districts = sorted(district_sales.items(), key=lambda x: x[1], reverse=True)
district_line = " | ".join(f"{d} {taka}{amount:,}" for d, amount in sorted_districts)
print(f"জেলা: {district_line} → সেরা {sorted_districts[0][0]}")

# ৫) সেরা কাস্টমার
best_customer = max(customer_spent, key=customer_spent.get)
print(f"সেরা কাস্টমার → {best_customer} ({taka}{customer_spent[best_customer]:,})")

# ৬) সবচেয়ে বড় অর্ডার (প্রোডাক্টের দাম ধরে)
biggest = max(orders, key=shop_utils.order_total)
print(f"সবচেয়ে বড় অর্ডার → #{biggest['id']} ({taka}{shop_utils.order_total(biggest):,})")

# ৭) set দিয়ে আলাদা জেলার সংখ্যা
print(f"আলাদা জেলা → {len(districts)}টা")
