# attempts = 0
# password = ""

# while password != "aditya" and attempts < 3:
#     password = input("Enter Password :")
#     attempts+=1
# if password == "aditya":
#     print("Access Granted ✅")
# else:
#     print("Access Denied 🔒")

# # using while loop count the no of rounds
# rounds = 0
# while rounds <= 3:
#     print("Round",rounds)
#     rounds+=1
# print("Done ✅")

# # Print numbers from 1 to 20.
# num = 0
# while num <= 20:
#     print(num,end=" ")
#     num +=1
# print("\nDone ✅")

# # Print numbers from 10 to 1.
# num = 10
# while num >= 0:
#     print(num,end=" ")
#     num -=1
# print("\nDone ✅")

# # enter possitive number and break the loop
# while True:
#     num = int(input("Enter possitive Number: "))
#     if num > 0:
#         break
#     print("try Again")

# # sum of digits
# n = 1234567890
# total = 0
# while n > 0:
#     total +=n % 10
#     n //= 10
# print(total)

# # Print all even numbers from 1 to 20.
# num = 0
# while num <= 20:
#     if num % 2 == 0:
#         print(num,end=' ')
#     num +=1

# print("\nDone ✅")

# # Print the multiplication table of 7.
# a = 7
# b = 1
# while b <= 10:
#     print(f"{a} * {b} = {a*b}")
#     b +=1
# print("\nDone ✅")

# # Print the sum of numbers from 1 to 50.
# sum = 0 
# num = 0 
# while num <= 50:
#     sum +=num
#     num +=1
# print("The sum of numbers from 1 to 50.",sum)

# # Print "Hello Python" 5 times.
# str = "hello world"
# num = 0
# while num < 5:
#     print(f"({num+1}){str}")
#     num += 1
# print("\nDone ✅")

# # Print all odd numbers from 1 to 15.
# num = 0 
# while num <= 15:
#     if num % 2 != 0:
#         print(num,end=' ')
#     num += 1
# print("\nDone ✅")

# # Print the squares of numbers from 1 to 10.
# num = 1
# while num <= 10:
#     print(f"({num})² : {num*num}")
#     num +=1
# print("\nDone ✅")

# # Keep asking the user for a number until they enter a positive one.
# while True:
#     num = int(input("Enter Possitive Number: "))
#     if num > 0:
#         print("You got it")
#         break
#     else:
#         print("keep trying")


# # Count how many digits are in a number (e.g. 98765 has 5 digits).
# num = 9876512345678
# count = 0
# while num > 0:
#     num //= 10
#     count+= 1
# print("Digits are in a number",num,"is",count ) 

# # Find the sum of digits of a number (e.g. 4821 gives 15).
# num = 7777
# total = 0
# while num > 0:
#     total += num % 10
#     num //= 10
# print('the sum of digits of a number:',total)

# # Reverse a number (e.g. 1234 becomes 4321).
# num = 55446612
# num1 = num
# rev = 0
# while num > 0:
#     rev = rev * 10 + num % 10
#     num //= 10
# print(f"{num1} become {rev}")

# # Find the factorial of a number (e.g. 5! = 120).
# n = 5
# a = n
# fact = 1
# while n > 0:
#     fact = fact*n
#     n -=1

# print(f"factorial of {a} is : {fact}")



# # Print the first 10 numbers of the Fibonacci series (0, 1, 1, 2, 3, 5...).
# a,b = 0, 1
# count = 0
# while count < 10:
#     a , b = b, a + b
#     print(a,end=' ')
#     count += 1

# # Keep taking numbers from the user and add them up. Stop when the user enters 0, then print the total.
# total = 0
# print("Enter any number to calculate if you want to quit then enter 0")
# while True:
#     n = int(input("Enter an number: "))
#     if n == 0:
#         print("you enterd '0' as we deside '0' for exit" )
#         break
#     else:
#         total += n
# print(f"total of all Numbers : ",total)

# # Count how many even and how many odd digits are in a number.
# num = 22222221013
# odd = 0 
# even = 0
# while num > 0:
#     if num % 2 == 0:
#         even += 1
#     else:
#         odd += 1
#     num //= 10
# print("total even Numbers: ",even)
# print("total odd Numbers : ",odd)


# # Number guessing game: the secret number is 7. Keep asking the user to guess. 
# # Print "Too high" or "Too low", and when correct, 
# # print the number of attempts.

# secret = 7
# attempt = 0
# while True:
#     num = int(input("Guess an secret Number: "))
#     attempt += 1
#     if num == secret:
#         print(f"Damn right! You got it in {attempt} attempts.")
#         break
#     elif num > 7:
#         print("Too High")
#     elif num < 7:
#         print("Too Small")


# num = 1212
# num1 = num
# rev = 0
# num1 = num
# while num > 0:
#     rev = rev * 10 + num % 10
#     num //= 10

# if num1 == rev:
#     print("number is Palandrome")
# else:
#     print("Number is Not Palendrome")

# Prime check: check whether a number is prime using a while loop.
num = 28

# if num < 2:
#     print("Number is not Prime")
# else:
#     i = 2
#     is_prime = True
#     while i < num:
#         if num % i == 0:
#             is_prime = False
#             break
#         i += 1
#     if is_prime:
#         print(num,"is prime")

#     else:
#         print(num,"is not prime")
name = "aditya"
print(type(name))