items = ["speaker","mike","laptop","headphones"]
# accessing elemens from the list
print("\nAccesing the list using index Number")

print(f"item 1 :{items[1]}")
print(f"item 2 : {items[2]}")
print(f"last item : {items[-1]}")


# slicing a list
# slicing means from big list cut a small list or make it small 
print("\nslicing of a list")
print(items[0:2])
print(f"last 2 items : {items[-2:]}")

# modifying a list
# modify means chang or replace item from the list
print("\nModifying List") 
print("\nmodifing list")
# items = ["speaker","mike","laptop","headphones"]
items[2] = "mackbook"
print(items)

# add more items in a list
print("\nadd more items in list")
items.append("Adapter")
items.append("PS 5")
print(items)

# remmove items from the list
print("\nremove from list")
items.remove("PS 5")
print(items)

# delete items or list using del keyword
print("\nDelete items using del keyword")
del items[-2]
del items[:]
print(items)

# re-assining the items 
items = ['speaker', 'mike', 'mackbook', 'headphones', 'Adapter', 'PS 5']
print(items)

# checking for existance
print("\ncheck if it is present or not")
print("PS 5" in items)
print("smartphone" in items)


# lenght of a list
print("\nLength of the list")
print(len(items))

# list comprehention
scores = [12,13,18,83,28]
for i in scores:
    print(i/2)

half = [i/2 for i in scores]
grace_5 = [i+5 for i in scores]
print("5 grace mark for each:",grace_5)
print("half of the each item:",half)