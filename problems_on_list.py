print("solving problems on list ")
fruits = ["apple", "banana", "mango", "grape", "orange"]
print(f"fruits:{fruits}")
print("\nAccesing fruits as per requirements")
# What will fruits[0] print?
print("fruit[0]: ",fruits[0])
# What will fruits[-1] print?
print("fruit[-1]: ",fruits[-1])
# How do you print "mango" using its index?
print("mango using index no: ",fruits[2])

# Slicing
print("\n\nslicing the list ")
# What will fruits[1:3] give?
print(fruits[1:3])
# What will fruits[:2] give?
print(fruits[:2])
# What will fruits[2:] give?
print(fruits[2:])
# Write code to get the list in reverse order.
print()
print("hii",fruits)
fruits.reverse()
print(fruits)

# Modifying
print("\n\nModifying the list ")
# Change "banana" to "kiwi".
fruits[fruits.index("banana")] = "kiwi"
print(fruits)
# Change the first item to "pear"
fruits[0] = "pear"
print(fruits)

# Append
print("\n\nAppending items uising append()")
# Add "papaya" to the end of the list.
fruits.append("papaya")
# What is the difference between append() and insert()?
fruits.insert(0,"greps")
print(fruits)

# append - append() will insert the item to the wnd of the list.
# insert - insert(index_no, item) will insert at your choice possition it will ask index no for adding

# Remove
print("\n\nusing remove() remove elements")

# Remove "mango" using remove().
fruits.remove("mango")
print(f"after removing mango fruits: {fruits}")
# What happens if you try to remove an item that isn't in the list?
# throw an error value is not in list

# Delete (del)
print("delete items using del keyword")

# Delete the item at index 1 using del.
print(f"before deliting: {fruits}")
del fruits[1]
print(f"after deleting : {fruits}")
# What is the difference between remove() and del?
# remove - removes if item present or else give error (valueError), cant remove slice of a list
# del - it is also remove item but eith the help of index number , can del slice if the list

# Which one removes and gives back the item: pop() or del?
na = fruits.pop()
print(na)
# ===> pop() remove and give it back which one was removed using pop method

# Checking existence
print("checking existance using in keyword")

# Write code to check whether "apple" is in the list.
# isss = input("enter fruit item name to check : ")
# if isss in fruits:
#     print("present at",fruits.index(isss),"possition")
# else:
#     print("not avalable")
# Write code to check whether "lemon" is not in the list.

# What type of value does the in check give back?
# ==> it return true and false 

# Length
print("using length function find the length")

# How do you find how many items are in the list?
print(f"total fruits in list: {len(fruits)}")
# What will len(fruits[1:4]) give?
print(f"length of the sliced list: {len(fruits[1:4])}")

# Comprehension
print("\n\ncomprehaention")
# Make a list of squares of numbers 1 to 5.
sqre = [i*i for i in range(1,6)]
print(sqre)
# Make a new list with all fruit names in capital letters.
frt = [i.upper() for i in fruits]
print(f"fruits in capital letter: {frt}")
# Make a new list with only fruits whose name has more than 5 letters.
length = [i for i in fruits if len(i) >= 5]
print(length)
# Make a list of even numbers from 1 to 20.
even = [i for i in range(21) if i%2 == 0]
print(even)


# Mixed challenge 🎯
# Take nums = [4, 9, 12, 7, 20, 3]. Write code to:
# a) Print the length
# b) Print the last item
# c) Print the middle 3 items
# d) Add 15 at the end
# e) Remove 9
# f) Check if 20 is in the list
# g) Make a new list with only numbers greater than 8
nums = [4, 9, 12, 7, 20, 3]
print(f"lenght of the nums: {len(nums)}")
print(f"last item of the list : {nums[-1]}")
print(f"middle 3 items of the list : {nums[2:5]}")
nums.append(15)
print(f"adding item 15 to the end: {nums}")
nums.remove(9)
print("remove 9 from the list :",nums)
print(20 in nums)
great = [i for i in nums if i > 8]
print(f"numbers grater than 8 : ",great)