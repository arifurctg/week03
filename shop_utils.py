FREE_DELIVERY_LIMIT = 1500
DHAKA_CHARGE = 60
OTHER_CHARGE = 120


def order_total(order):
    """একটা অর্ডারের প্রোডাক্টের মোট দাম (ডেলিভারি ছাড়া)"""
    total = 0
    for item in order["items"]:
        total += item["price"] * item["qty"]
    return total


def delivery_charge(district, amount=0):
    """ডেলিভারি চার্জ; ৳1,500+ অর্ডারে ফ্রি"""
    if amount >= FREE_DELIVERY_LIMIT:
        return 0
    if district == "Dhaka":
        return DHAKA_CHARGE
    return OTHER_CHARGE
