# error handaling in python
# error = error is a mistake in program becouse of this error 
# program wont run properly
# it might be 
# syntax error: mistake in syntax
# type error: adding two different data types(2+ "hello world"),
# NameError: without assining accessing vareables
# IndexError: access element out of range
# KeyError : key not present in dictionary
# ValueError: converting string into number
# ZeroDivisionError : dividing number by zero

# y
# x = 2 + "hello"
# print(y)
# ls = [0,1,2]
# ls[3]
# d = {'k1':"k2"}
# d['k2']
# print(d)
# name =int("hello")
# 10 / 0

# error handaling : if we dont handle the error our code stops functioning from that line of code after handling error it 
# will skip the line of code and run the rest of the code

number = input("enter an Number: ")
try:
    number = int(number)
except ValueError:
    print("Enter appropreate Number")
print("this is the verry important line of the code this must be run in any condition")