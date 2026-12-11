import datetime

members = {
    "রাফি": {"meals": 0, "deposit": 0},
    "নিলয়": {"meals": 0, "deposit": 0},
    "সাকিব": {"meals": 0, "deposit": 0},
}

# বাজার: ("1 Dec", "রাফি", 2400) এই রকম tuple-এর list
bazar = []


def get_positive_number(prompt):
    """0 বা মাইনাস সংখ্যা দিলে আবার জিজ্ঞেস করবে।"""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  ভুল! শুধু সংখ্যা লিখুন।")
            continue
        if value <= 0:
            print("  ভুল! 0 বা মাইনাস সংখ্যা দেওয়া যাবে না, আবার লিখুন।")
            continue
        return value


def get_member_name(prompt):
    """মেসে নেই এমন নাম দিলে বলে None ফেরত দেবে।"""
    name = input(prompt).strip()
    if name not in members:
        print("এই নামে মেসে কেউ নেই")
        return None
    return name


def add_meal():
    name = get_member_name("কার মিল? ")
    if name is None:
        return
    count = get_positive_number("কতটা মিল? ")
    members[name]["meals"] += int(count)
    print(f"  ঠিক আছে, {name}-এর মোট মিল {members[name]['meals']}")


def add_deposit():
    name = get_member_name("কে টাকা জমা দিল? ")
    if name is None:
        return
    amount = get_positive_number("কত টাকা জমা? ")
    members[name]["deposit"] += amount
    print(f"  ঠিক আছে, {name}-এর মোট জমা ৳{members[name]['deposit']:,.0f}")


def add_bazar():
    date = input("বাজারের তারিখ (যেমন 1 Dec): ").strip()
    name = get_member_name("কে বাজার করল? ")
    if name is None:
        return
    amount = get_positive_number("কত টাকার বাজার? ")
    bazar.append((date, name, amount))
    print(f"  ঠিক আছে, ({date}, {name}, {amount:,.0f}) যোগ হয়েছে")


def meal_rate():
    """মিল রেট return করে, print করে না। মিল না থাকলে None।"""
    total_meals = sum(m["meals"] for m in members.values())
    if total_meals == 0:
        return None
    total_bazar = sum(item[2] for item in bazar)
    return total_bazar / total_meals


def total_bazar():
    return sum(item[2] for item in bazar)


def report():
    rate = meal_rate()
    if rate is None:
        print("এখনো কোনো মিল যোগ হয়নি")
        return

    today = datetime.date.today().strftime("%d %B %Y")
    print("=" * 40)
    print(f"মাসের হিসাব  (আজকের তারিখ: {today})")
    print("=" * 40)
    print(f"মোট বাজার ৳{total_bazar():,.0f} | মিল রেট ৳{rate:,.2f}")

    for name, data in members.items():
        cost = data["meals"] * rate
        balance = data["deposit"] - cost
        if balance >= 0:
            print(f"{name}: খরচ ৳{cost:,.0f} → ৳{balance:,.0f} ফেরত পাবে")
        else:
            print(f"{name}: খরচ ৳{cost:,.0f} → ৳{abs(balance):,.0f} দিতে হবে")

    fund = sum(m["deposit"] for m in members.values()) - total_bazar()
    print(f"মেসের ফান্ডে বাকি আছে ৳{fund:,.0f}")

    # কে সবচেয়ে বেশি বাজার করেছে
    spent = {}
    for _, name, amount in bazar:
        spent[name] = spent.get(name, 0) + amount
    if spent:
        top_name = max(spent, key=spent.get)
        print(f"সবচেয়ে বেশি বাজার করেছে: {top_name}, ৳{spent[top_name]:,.0f}")
    print("=" * 40)
