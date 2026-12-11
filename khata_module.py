def add_due(khata,name,amount):
    ''' add dues, amount 0 or negative return error '''
    if amount < 0:
        return "amount must be greater 0"
    if name in khata:
        khata[name] += amount
    else:
        khata[name] = amount
    return khata[name]

def total_due(khata):
    # return total dues
    return sum(khata.values())

def top_debtor(khata):
    if not khata:
        return None
    return max(khata.items(), key=lambda item: item[1])

def pay(khata, name, amount=None):
    if amount is not None and amount <= 0:
        return "Amount must greater 0(Zero)"
    if name not in khata:
        return None
    if amount is None:
        amount = khata[name]
    if amount >=khata[name]: 
        ret_amnt = amount - khata[name]
        del khata[name]
        return ret_amnt
    else:
        khata[name] -= amount
        return 0
    
def report(khata):
    """All customer and their dues prin"""
    print("\n====== Dues Khata for Grocery Shop ======")
    if not khata:
        print("There is no dues in Khata")
    else:
        for name, amount in khata.items():
            print(f"{name}: Tk. {amount}")
        print("------------------------------------")
        print(f"Total Dues: Tk. {total_due(khata)}")
    print("====================================\n")

def add_many(khata, *entries):
    results = []
    for name, amount in entries:
        res = add_due(khata, name, amount)
        results.append((name, res))
    return results


