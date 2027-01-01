# orders = [
#     {"id": 1, "customer": "Asha",  "city": "Bengaluru", "amount": 250},
#     {"id": 2, "customer": "Ravi",  "city": "Pune",      "amount": 400},
#     {"id": 3, "customer": "Asha",  "city": "Bengaluru", "amount": 150},
#     {"id": 4, "customer": "Meena", "city": "Chennai",   "amount": None},
#     {"id": 2, "customer": "Ravi",  "city": "Pune",      "amount": 400},
# ]
# cities = {"Bengaluru": "Karnataka", "Pune": "Maharashtra", "Chennai": "Tamil Nadu"}

# # # Print every key and value of the first order
# # for i in orders[:1]:
# #     for j, k in i.items():
# #         print(f"{j} : {k}")

# # Replace missing amounts with 0
# for i in orders:
#     if i["amount"] is None:
#         i["amount"] = 0
#     else:
#         print(i[ ])

# 1. Lets say we have a list L1 = [1,2,3,4,4,3,2,5] ,now identify most repetative element
L1 = [1,2,2,2,2,2,3,3,4,4,3,2,5] 
# d = {}
# for i in L1:
#     count = 0

#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1
# print(d)
# temp = 0
# final = None
# for k,v in d.items():
#     if v > temp:
#         temp = v
#         final = k
# print(f"most repetative elements is : {final} - '{d[2]}' times")
# L1 = [1,2,2,2,2,2,3,3,4,4,3,2,5] 
# high = 0
# maxx = None
# for i in L1:
#     c = L1.count(i)
#     if c > high:
#         high = c
#         maxx = i
# print(f"most repetative element : {maxx}")

# a = "silent"
# b = 'listence'
# anna = None
# for i in a :
#     if i in b:
#        anna = True 
#     else:
#         anna = False
# if anna ==  True :
#     print("Annagram")
# else:
#     print("not annagram")