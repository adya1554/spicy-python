# budget = 100
# ticket_price = 90
# if ticket_price <= budget:
#     print('Ewwwww, you can go to movie!')
# else:
#     print("sad, i you dont have enough money!")

marks = int(input("Enter your Marks : "))
if marks >= 90:
    print("A+")

elif marks >= 85 and marks < 90:
    print("A")

elif marks >= 80 and marks < 85:
    print("B")

elif marks >= 75 and marks < 80:
    print("B+")

elif marks >= 70 and marks < 75:
    print("B")

elif marks >= 65 and marks < 55:
    print("poor")

elif marks >= 35 and marks < 55:
    print("pass")
else :
    print("fail")


