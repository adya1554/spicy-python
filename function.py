# function = function is a block of re-useble blockmof code design to perform specefic task
# function difine bby using 'def' keyword
# in function there are two types 
# 1. built in function
# 2. user define function 
# 3. lamda function 
# 4. specealized function / recursive function

# 1.built in function - alredy code written in the python we just need to access it
print("hii")
a = max(1,2,3)
a = min(1,2,3)
sum([10,20,40])
print(type(10))

# 2.user defined function : user will create as per the requirements using def keyword

def hii():
    print("good morning!")

hii()

def hello(name):
    print(f"Good Morning {name}")
hello("kedar")

def addition(a, b):
    return a + b
add = addition(12,45)
print(f"addition of 2 numbers : {add}")

# 1)Write a function say_hello() that prints "Hello, Python!". Then call it 3 times.
def say_hello():
    print("Hello Python!")
say_hello()
say_hello()
say_hello()

# 2. Write a function show_menu() that prints 3 menu items on 3 lines
def show_menu():
    print("menu 1")
    print("menu 2")
    print("menu 3")
show_menu()

# 3.What happens if you define a function but never call it? Test it.
def show_menus():
    print("menu 1")
    print("menu 2")
    print("menu 3")

# 4.What error do you get if you call a function before defining it? Test it.
# morning()


# need to define function first after defing if we not call thats fine 
# it wont throw any error but without defing if we call it gives error

# 2. Parameterized functions
# 5.Write greet(name) that prints "Hello, <name>".
def greet(name):
    print(f"Hello {name}")
greet("Nagashree")

# 6.Write add(a, b) that prints the sum of two numbers.
def add(a, b):
    print(a+b)
add(10,30)

# 7.Write square(n) that prints the square of a number.
def square(n):
    return n * n
print(square(5))

# 8.What happens if you call add(5) with only one value? Run it and read the error.
def add(a, b):
    print(a+b)
# add(10)

# 9.Write show_info(name, age, city) that prints one sentence using all three.
def show_info(name, age, city):
    print(f"My name is {name}, i am {age} years old and i am curruntly in {city} my dream city :)")
show_info("Aditya","23","Akkol")

# 10.Write multiply(a, b) that returns the product. Store the result in a variable and print it.
def multiply(a,b):
    return a*b
mul = multiply(12,23)
print(f"multiflication of 2 given Numbers is :{mul}")

# 11.Write is_even(n) that returns True or False.
def is_even(n):
    if n % 2 == 0:
        return True

print(is_even(2))

# 12.Write largest(a, b, c) that returns the biggest of three numbers without using max().
def largest(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else: 
        return c

print(f"largerst of given number is {largest(1,2,3)}")

# 12.Write count_vowels(text) that returns how many vowels are in the text.

def count_vowels(text):
    count = 0
    for i in text:
        if i.lower() in "aeiou":
            count += 1
    return count
vowels = count_vowels("hello i am Aditya and i am learning Python from scratch and indepth")
print(f"total vowels in given text  {vowels}")


def hello():
    print("Hi")

x = hello()
print(x)

# 15.Write a function that returns two values (sum and average of a list). How do you receive both?
def sum_avarage(a, b):
    return a + b,( a + b)/ 2
    print("hello")
su,av = sum_avarage(10,20)
print(f"sum of numbers {su}")
print(f"average of numbers {av}")  


# 16.What happens to the code written after a return line inside a function?
# # code not run or cant read by compiler

# 17.Write greet(name="Guest"). Call it with and without a name.
def greet(name="guest"):
    return f"Hello, {name}"
print(greet())

# 22. Call show_info(name, age, city) using keyword arguments in a different order than defined.
def show_info(name, city, age):
    return f"{name} is {age} old. he was living in {city}"
print(show_info(city="Bangalore", age=23,name='Aditya')) 


# 23.Write book_ticket(name, seats=1, city="Bengaluru"). Call it changing only the city.
def book_ticket(name, seats=1,city="Bangaluru"):
    return f"Booking Succesful \n {name}:{seats},\n Destination:{city}"
print(book_ticket(name="Adya",city="Mumbai"))

# 24.Which of these calls is invalid, and why?
# show_info("Asha", city="Mysuru", 25) = not run becouse keyword not follows sequence
# show_info("Asha", 25, city="Mysuru")   # this will run cous it follows sequence

# 25.Write a function that accepts *args and returns the sum of all numbers passed in.
def sums(*args):
    return sum(args)
print(sums(1,2,3,4,5,6,7,8))

# # 26.Write a function that accepts **kwargs and prints each key and value.
def printer(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")
printer(name="aditya", role="gogo role", cloud= "dog cloud")

def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Example usage:
print_kwargs(name="Alice", role="DevOps Engineer", cloud="AWS")


count = 0

def increase():
    count = count + 1

increase()
print(count)