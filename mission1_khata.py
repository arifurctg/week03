import khata_module as km 
khata = {}
# add dues
km.add_due(khata, "Rahim", 500)
km.add_due(khata, "Karim", 1200)
km.add_due(khata, "Rahim", 300)
km.add_due(khata, "Sumi", 450)

print("Khata", khata)
print(f"Total Dues: Tk. {km.total_due(khata)}")
print("Top Most Dues :", km.top_debtor(khata))

ret_amount = km.pay(khata, "Karim", 700)
print(f"Karim pay Tk. 700  -> Return Tk. {ret_amount}, Karim Else dues Tk. {khata.get('Karim', 0)}")

ret_amount = km.pay(khata, "Sumi")
print(f"Sumi (Without Amount)  -> Full 450 Paid, Sumi's no dues,So She Released from Dues khata ")

ret_amount = km.pay(khata, "Rahim", 1000)
print(f"Rahim pay 1000  -> Return Tk. {ret_amount}, Rahim's no dues,So He Released from Dues khata")

print("Now: Khata", khata, f"| Total Dues: Tk. {km.total_due(khata)}")

# unknown customer

result = km.pay(khata, "Jamal", 100)
if result is None:
    print("Jamal -> No Dues by this Name ")

err = km.add_due(khata, "Rahim", -50)
print("Rahim -50 →", err)

# Report Print
km.report(khata)

# many dues entries by add_many() 

notun_khata = {}
km.add_many(notun_khata, ("Rahim", 500), ("Karim", 1200), ("Sumi", 450))
km.report(notun_khata)






