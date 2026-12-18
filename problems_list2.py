# Write code that adds "swift" to words only if it isn't already there.
nums = [4, 9, 12, 7, 20, 3, 9, 15]
words = ["python", "java", "go", "rust", "c", "kotlin"]
# print("add new lang if not avalable")
# if "swift" in words:
#     print("langauge is alredy avalable")
# else:
#     words.append("swift")
# print(words)

# # Count how many times 9 appears in nums. Do it in two different ways.
# count = 0
# for i in nums:
#     if i == 9:
#         count +=1
# print(f"9 apears in list '{count}' times")

# print("number 9 is appears in a list:",nums.count(9),"times")

# print("9 appaers in a list : ",len([i for i in nums if i ==9]))

# print(f"9 num appears in list : {sum(1 for i in nums if i == 9)}")


# # Check whether all items in ["go", "c"] are present in words.
# present = True
# check = ["go", "c"]
# for i in check:
#     if i not in words:
#         present = False
# if present == False:
#     print("not avalable")
# else:
#     print("both avalable")

# Find the longest word in words. What if two words tie?
size = [i for i in words]