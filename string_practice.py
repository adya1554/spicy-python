# 1.Reverse a string without using [::-1].
def rev(string):
    res = ""
    for i in string:
        res = i + res
    return res
print(f"reverce of given string:{rev("Aditya")}")

# 2.Count the vowels and consonants in a string.
def owels(string):
    count = 0
    for i in string:
        if i.lower() in "aeiou":
            count += 1
    return count
o = owels("AEIOU")
print(f"Total no of owels in privided string are : {o}")

# 3.Check whether a string is a palindrome ("madam"). Ignore capital letters.
def palindrome(string):
    check = ''
    check = string[::-1]
    if string == check:
        return "string is Palindrome"
    else:
        return "string is not Palindrome"
print(palindrome('madam'))

# 4.Count how many times each character appears in a string (like "banana" gives a:3, b:1, n:2).
def count_ch(string):
    count = {}
    for i in string:
        if i in count:
            count[i] += 1
        else:
            count[i] = 1 
    return count
print(count_ch('Aditya Magadum'))

# 5.Clean this: "  RAVI sharma  " into "Ravi Sharma".
name = "  RAVI sharma  "
print(f"clear name : {name.strip().title()}")

# 6.Remove the - and spaces from "98765 - 43210".
phone = "98765 - 43210"
ph = phone.replace(' - ', "")
print(ph)

# 7.Split "101,Asha,Bengaluru,45000" and print the name and city.
add = "101,Asha,Bengaluru,45000"
f = add.split(",")
flat_no,name,city,pin = f[::]
print(name,city)

# 8.From a list of filenames, keep only those ending with .json.
filenames = ['hello.py','string.py','index.html','home.json','game.json']
json = []
for i in filenames:
    json = filenames.endswith(".json")