# python library 
import math as m 
print(m.sqrt(99))

print(m.pi)

print(m.pow(2,3))

import random as r
print(r.randint(1000,3000))

list1 = ['green','yellow','blue','white','grey','pink','black']
print(list1)
print(r.choice(list1))
print(r.choices(list1,k=4))

print(r.shuffle(list1))

print(f"square root of 144 is : {m.sqrt(144)}")

# Find the area of a circle with radius 7 (area = pi × r²).
print(f"redious of a circle of 7 inch : {m.pi*m.pow(7,2)}")

# Find 5 to the power 4 in two ways.
print(f"1.power of 5 : {m.pow(5,4)}")
print(f"2.power of 5 : {5**4}")

# Print ceil and floor of 9.5.
print(f"celing of given Number: {m.ceil(9.5)}")
print(f"floor of given Number: {m.floor(9.5)}")

# Make a list of 5 cities and pick one randomly.
city = ['Delhi', "pune","nashik","mumbai","kolhapur",'gujrat']
print(f"pick one random item from list: {r.choice(city)}")

def throw_diece():
    return r.randint(1,6)
a = throw_diece()

print(f"you get : {a}")


# From order IDs 101 to 120, pick 5 without repeats (data testing use).
ids = list(range(101, 120))
print(f"unique 5 ids from list without repeting : {r.sample(ids, 5)}")

# Generate a 4-digit OTP.
print(f"Generated 4 digit Opt : {r.randint(1000,9999)}")