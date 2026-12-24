# # # Salary conversion
# salary = "25000d"
# try:
#     sal = int(salary)
# except ValueError:
#     print("provide proper salary ")

# #01.Run print(10 / 0). What error do you get? Read the last line.
# try:
#     n = 10/0
#     print(n)
# except ZeroDivisionError:
#     print("cant devide with zero")

# # 02.Run int("abc"). What error is it?
# try:
#     int(abc)
# except NameError:
#     print("provide propper value")


# # 03.Run nums = [1, 2, 3] then print(nums[10]). What error is it?
# nums = [1, 2, 3]
# try:
#     print(nums[11])
# except IndexError:
#     print("you are printing value out of index")

# # 04.Run d = {"a": 1} then print(d["b"]). What error is it?
# di = {'a' : 1}
# try:
#     print(di['b'])
# except KeyError:
#     print("'KeyError' key not present in the dictonary")

# # # 05.Write code that asks the user for a number and prints "Invalid number" if they type text.
# try:
#     num = int(input("enter an Number: "))
#     print("you enterd number:",num)
# except ValueError:
#     print("Invalid Error !")

# # 06.Write a division program that prints a friendly message when the user divides by zero.
# try:
#     a = int(input("Enter an Number: "))
#     x = a / 0
# except ZeroDivisionError:
#     print(f"divide with other numebr anything else apart from zero")


# # 07.What happens to the code after the error line inside try? Test it.
# try:
#     print("line 1")
#     print(10/0)
#     print("line 3")
#     print("line n")
# except ZeroDivisionError:
#     print(f"Error cought")

# print("program continue as never happen anything")

# # What happens if you use except but the error type doesn't match? 
# # Test with a ZeroDivisionError caught by except ValueError.
# try:
#     num = int("20")
#     num2 = 0
#     print(num/num2)
# except  ZeroDivisionError:
#     print("diveide with other number")

# # Write code that handles both ValueError and ZeroDivisionError with different messages.
# try:
#     n1 = 10
#     n2 = int('Adi')
#     print(n1/n2)
# except ZeroDivisionError:
#     print("divide with other Numebr apart from 0")

# except ValueError:
#     print("proper value not provided")

# # Write code that handles both ValueError and ZeroDivisionError with different messages.
# try:
#     n1 = 10
#     n2 = 'as'
#     print(n1+n2)
# except (ValueError, ZeroDivisionError,TypeError):
#     print("invalid Error")

# Exception is the parent of almost all common errors, and as e stores the error in the variable e.
try:
    n1 = 10
    n2 = ';'
    print(n1/n2)
except (ZeroDivisionError,TypeError,ValueError) as e:
    print(f"Error: {e}")
