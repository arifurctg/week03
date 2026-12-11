# বিয়ের দাওয়াতের লিস্ট

groom = ["রহিম চাচা", "করিম মামা", "সুমি খালা", "জামাল ভাই", "রহিম চাচা", "নাসির স্যার"]
bride = ["সুমি খালা", "নাসির স্যার", "রুবি আপা", "তানভীর", "রুবি আপা"]
friends = ["তানভীর", "সাকিব", "জামাল ভাই"]

# হলের তথ্য বদলাবে না, তাই tuple: (নাম, ধারণক্ষমতা)
hall = ("শাপলা কমিউনিটি সেন্টার", 25)

PRICE_PER_GUEST = 350  # জনপ্রতি খাবারের খরচ (টাকা)


def find_duplicates(lst):
    """যে নামগুলো একাধিকবার আছে, সেগুলোর set"""
    guest = set()
    duplicates = set()
    for name in lst:
        if name in guest:
            duplicates.add(name)
        guest.add(name)
    return duplicates


def clean(lst):
    """duplicate বাদ দিয়ে সাজানো list"""
    return sorted(set(lst))


def total_guests(cards, per_card=4):
    return cards * per_card


def all_guests(*lists):
    """যত খুশি লিস্টের union"""
    return set().union(*lists)


def bn(number):
    """ইংরেজি অঙ্ককে বাংলা অঙ্কে বদলায়"""
    return str(number).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))


def report(cards, per_card):
    name, capacity = hall  # tuple unpacking
    guests = total_guests(cards, per_card)

    print(f"\nপ্রতি কার্ডে {per_card} জন ধরে মোট অতিথি: {guests} জন")
    if guests > capacity:
        print(f"{name} এ {bn(guests - capacity)} জন বেশি হয়ে যাচ্ছে ⚠️")
    else:
        print(f"{bn(capacity - guests)}টা সিট খালি থাকবে")
    print(f"খাবারের মোট খরচ: ৳{guests * PRICE_PER_GUEST:,}")


# ---------- set operation ----------
groom_set = set(groom)
bride_set = set(bride)

invited = groom_set | bride_set      # union: দুই পক্ষ মিলিয়ে
common = groom_set & bride_set       # intersection: দুই পক্ষেরই
only_groom = groom_set - bride_set   # difference: শুধু বরপক্ষ
only_bride = bride_set - groom_set   # difference: শুধু কনেপক্ষ

# ---------- ফলাফল ----------
print("বরপক্ষের duplicate:", find_duplicates(groom))
print("কনেপক্ষের duplicate:", find_duplicates(bride))
print("বরপক্ষ (পরিষ্কার):", clean(groom))
print("কনেপক্ষ (পরিষ্কার):", clean(bride))
print(f"মোট কার্ড: {len(invited)}টা")
print("দুই পক্ষেরই আত্মীয়:", ", ".join(sorted(common)))
print("শুধু বরপক্ষের:", ", ".join(sorted(only_groom)))
print("শুধু কনেপক্ষের:", ", ".join(sorted(only_bride)))

report(len(invited), per_card=4)
report(len(invited), per_card=3)

everyone = all_guests(groom, bride, friends)
print(f"\nবন্ধুসহ তিন লিস্ট মিলিয়ে কার্ড: {len(everyone)}টা")

# ---------- tuple বদলানোর চেষ্টা ----------
# hall[1] = 30 লিখলে TypeError হয়:
#   'tuple' object does not support item assignment
# কারণ tuple immutable, অর্থাৎ তৈরি হওয়ার পর এর কোনো উপাদান বদলানো,
# যোগ করা বা মোছা যায় না। তাই যে তথ্য ভুলেও বদলানো উচিত নয়, তা tuple-এ রাখা ভালো।
try:
    hall[1] = 30
except TypeError as error:
    print("hall[1] = 30 চালালে:", error)

# ---------- টেস্ট ----------
assert find_duplicates(groom) == {"রহিম চাচা"}
assert find_duplicates(bride) == {"রুবি আপা"}
assert len(invited) == 7
assert common == {"সুমি খালা", "নাসির স্যার"}
assert only_groom == {"রহিম চাচা", "করিম মামা", "জামাল ভাই"}
assert only_bride == {"রুবি আপা", "তানভীর"}
assert total_guests(7) == 28 and 28 * PRICE_PER_GUEST == 9800
assert total_guests(7, 3) == 21 and 21 * PRICE_PER_GUEST == 7350
assert len(everyone) == 8

