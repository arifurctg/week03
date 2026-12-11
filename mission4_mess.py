from mess_utils import add_meal, add_deposit, add_bazar, report


def show_menu():
    print()
    print("====== মেসের মিল ম্যানেজার ======")
    print("1. মিল যোগ")
    print("2. টাকা জমা")
    print("3. বাজার খরচ")
    print("4. মাসের হিসাব")
    print("5. বের হও")


while True:
    show_menu()
    choice = input("আপনার পছন্দ (1-5): ").strip()

    if choice == "1":
        add_meal()
    elif choice == "2":
        add_deposit()
    elif choice == "3":
        add_bazar()
    elif choice == "4":
        report()
    elif choice == "5":
        print("হিসাব শেষ, ভালো থাকবেন!")
        break
    else:
        print("ভুল! 1 থেকে 5-এর মধ্যে সংখ্যা দিন।")
