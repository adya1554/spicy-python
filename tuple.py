# # tuple ()

# # dict{}
# # list[]

# # how do create tuple 
# # ypu crate tuple like list 
# my_tuple = (1,2,3)


# # accessing tuple element
# print(my_tuple[0])
# print(my_tuple[1])
# print(my_tuple[2])

# # tuple oparation

# tp1 = (1,2,3)
# tp2 = ('a','b','c')

# print(tp1+tp2)
# print(tp1+tp2)

# # tuple unpacking
# a,b,c = tp1
# print(a)
# print(b)
# print(c)

# # once create tuple cannot change cannot modify
# # tuples are immutable, we cannot add new item, cant remove items

# rows = [(1, "Asha", "Pune"), (2, "Ravi", "Mysuru")]
# for i in rows:
#     a,b,c = i
#     print(f"{b} lives in {c}")


orders = [
    (101, "Asha", "Bengaluru", 2500),
    (102, "Ravi", "Mysuru", 1800),
    (103, "Meena", "Bengaluru", 3200),
    (104, "John", "Pune", None),
    (102, "Ravi", "Mysuru", 1800),
    (105, "Sara", "Mysuru", 4100),
]

# # Task 1: Read the rows (easy)
# for i in orders:
#     id,name,city,spend = i
#     print(f"'{name}' from {city} spent {spend}/-.")

# Task 2: Remove duplicates (easy)
for i in set(orders):
    print(i)   

# # Task 3: Data quality check (medium)
# valid = []
# reject = []
# for id,name,city,sal in orders:
#     if sal is None:
#         reject.append((id,name,city,sal))
#     else:
#         valid.append((id,name,city,sal))
# print("all rejections")
# print(reject)

# print("all approvals")
# print(valid)

customer = {('Asha',"Bengaluru"): 2500, ('Sara','Mysuru'): 4100}
print(customer)