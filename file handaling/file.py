# with open("info.txt", "r") as f:
#     print(f.read())

# with open("info.txt", 'a') as a:
#     a.write("this is written from anather file using append method\n")

# with open("info.txt", "r") as f:
#     print(f.read())

# import csv
# with open('emp.csv', 'w', newline='') as c:
#     writer = csv.writer(c)
#     writer.writerow(['id','ename','sal'])
#     writer.writerow([1,'Aditya',5000])
#     writer.writerow([2,'Abhishek',3050])
#     writer.writerow([3,'Ganesh',2500])
#     writer.writerow([4,'Chida',1500])
#     writer.writerow([5,'Akshay',500])
#     writer.writerow([6,'sourabh',3000])
#     writer.writerow([7,'Manoj',5400])


# import pandas as pd
# print(pd.read_csv('emp.csv'))
# print()
# with open('sales.csv', 'w', newline= '') as sales:
#     writer = csv.writer(sales)
#     writer.writerow(["id",'item','Quantity'])
#     writer.writerow([1,'Smartphone',2])
#     writer.writerow(['2','Laptop',1])
#     writer.writerow([3,'TV',2])
# print(pd.read_csv('sales.csv'))

# # 1.Create notes.txt and write 3 lines into it using with open(...).
# with open("notes.txt", 'w',newline="") as notes:
#     notes.write("this is verrry important notes\n")
#     notes.write("this is second important line\n")
#     notes.write("third and last important line of the notes\n")

# with open("notes.txt", 'r') as notes:
#     print(notes.read())

# # 02.What happens if you open notes.txt with mode "w" a second time and write a new line? Test it.
# with open("notes.txt", "w") as notes:
#     notes.write("line 1\n")
#     notes.write("line 2 \n")
#     notes.write("line 3 \n")

# with open("notes.txt", "w") as notes:
#     notes.write("Golden Line of the deced \n")

# with open("notes.txt", "r") as notes:
#     print(notes.read())

# # 03.Read the file line by line using a for loop.
# with open('notes.txt','r') as re:
#     for line in re:
#         print(line.strip())

# # 04.Read all lines into a list using readlines(). 
# # What is the problem with the \n at the end of each line, and how do you remove it?
# with open("notes.txt", "r") as read:
#     # print(read.readlines())
#     line = [line.rstrip("\n") for line in read.readlines()]
# print(line)

# # 05.Print only the first 2 lines of a file.
# with open("notes.txt", 'r') as read:
#     l = [i.strip("\n") for i in read.readlines()]
#     print(l[0])
#     print(l[1])

# with open("notes.txt", 'r') as read:
#     for i in read.readlines()[:2]:
#         print(i.strip("\n"))

# 06.Count how many lines are in a file.
# with open("info.txt", 'r') as info:
#     lines = info.readlines()
#     print("lines count with blank line")
#     print(f"total lines present in info.txt : {len(lines)}")
    

    
# with open("info.txt", "r") as info:
#     count = sum(1 for line in info if line.strip())

# print(f"Non-blank lines in info.txt: {count}")/

# with open("info.txt",'r') as re:
#     count = sum(1 for line in re if line.strip() )
# print(f"non blank liness in info.txt : {count}")

# # 07.Count how many times the word "python" appears in a file, ignoring capital letters.
# import re
# with open("info.txt", "r") as a:
#     file = a.read().lower()
# count = len(re.findall(r"\bpython\b",file))
# print(f"python word apears in info.txt file '{count}' times")

# # 08.Add a new line to the end of notes.txt without deleting the old ones.
# with open("notes.txt", 'a') as note:
#     note.write("this line is writing for question no 8 append file without erasing old data")
# with open('notes.txt','r') as r:
#     print(r.read())

# 09.Write a function log(message) that appends a message to app.log.
def log(message):
    with open("zero_error.txt", "a") as f:
        f.write(f"{message}\n")

log("App started")
log("User logged in")
log("user logout")