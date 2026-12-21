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
files = ["users.json", "sales.csv", "orders.json", "notes.txt", "config.json"]
json = []
for i in files:
    if i.endswith(".json"):
        json.append(i)
print(f"file name with json extenction: {json}")


# 9.From "2026-12-21 10:15:30 ERROR Disk full", print only the log level.
error = "2026-12-21 10:15:30 ERROR Disk full"
details = error.split(" ")
date,time,e,f,g = details
print(e,f,g)

# 10.Check whether an email has both @ and ..
email = "adya1554@gmailcom"
if '@' in email and "." in email:
    print("both avalable")
else:
    print("Invalid")

# 11.Count how many times each city appears in a list of cities.
citys = ['kohlapur', 'belguim','chikkodi','nippani','hubbali','nippani','kohlapur',]
ccity = {}
for i in citys:
    
    if i in ccity:
        ccity[i] +=1
    else:
        ccity[i] = 1
print(ccity)


# 12.Given ["Asha,45000", "Ravi,52000", "Meena,38000"], build a dictionary like {"Asha": 45000, ...}.
emp = ["Asha,45000", "Ravi,52000", "Meena,38000"]
result = {}
for i in emp:
    name,salary = i.split(",")
    result[name] = int(salary)
print(result)
# 13.From "101,Asha,Bengaluru,45000", print the name and the salary as a number.
details = "101,Asha,Bengaluru,45000"
feilds  = details.split(',')
id,name,city,sal = feilds
print(name,int(sal))

# 14.From the log line "2026-12-21 10:15:30 ERROR Disk full", print only the log level and the date.
errors = "2026-12-21 10:15:30 ERROR Disk full"
different = errors.split(' ')
date,time,log_lavel,disk,full= different
print(f"log level '{log_lavel}',and date of the error '{date}'")

# 15.Turn ["id", "name", "city"] into the string "id,name,city".
list1 = ["id", "name", "city"]
str1 = ' '.join(list1)
print(str1)

# 16.Turn ["2026", "12", "21"] into "2026-12-21".
turn = ["2026", "12", "21"]
turntostr = ' '.join(turn)
print(turntostr)