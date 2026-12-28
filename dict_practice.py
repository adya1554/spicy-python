orders = [
    {"id": 1, "customer": "Asha",  "city": "Bengaluru", "amount": 250},
    {"id": 2, "customer": "Ravi",  "city": "Pune",      "amount": 400},
    {"id": 3, "customer": "Asha",  "city": "Bengaluru", "amount": 150},
    {"id": 4, "customer": "Meena", "city": "Chennai",   "amount": None},
    {"id": 2, "customer": "Ravi",  "city": "Pune",      "amount": 400},
]
cities = {"Bengaluru": "Karnataka", "Pune": "Maharashtra", "Chennai": "Tamil Nadu"}

# # Print every key and value of the first order
# for i in orders[:1]:
#     for j, k in i.items():
#         print(f"{j} : {k}")

# Replace missing amounts with 0
for i in orders:
    if i["amount"] is None:
        i["amount"] = 0
    else:
        print(i[ ])