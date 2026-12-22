# # Salary conversion
# salary = "25000d"
# try:
#     sal = int(salary)
# except ValueError:
#     print("provide proper salary ")

#01.Run print(10 / 0). What error do you get? Read the last line.
try:
    n = 10/0
    print(n)
except ZeroDivisionError:
    print("cant devide with zero")

# 02.Run int("abc"). What error is it?
try:
    int(abc)
except NameError:
    print("provide propper value")


# 03.Run nums = [1, 2, 3] then print(nums[10]). What error is it?
nums = [1, 2, 3]
try:
    print(nums[11])
except IndexError:
    print("you are printing value out of index")

# 04.Run d = {"a": 1} then print(d["b"]). What error is it?
di = {'a' : 1}
try:
    print(di['b'])
except KeyError:
    print("'KeyError' key not present in the dictonary")

# 05.Run open("missing.csv"). What error is it?
