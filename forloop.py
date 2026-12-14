# # Print numbers from 1 to 10.
# print("\nNumbers from 1 to 10")
# for i in range(1,11):
#     print(i,end=' ')
# print()

# # Print numbers from 1 to 20.
# print("\n\nNumbers from 1 to 20 using for loop")
# for i in range(1,21):
#     print(i,end=" ")

# # Print numbers from 10 to 1.
# print("\n\nNumbers from 10 to 1 in reverce manner")
# for i in range(10,0,-1):
#     print(i,end=" ")

# # Print all even numbers from 1 to 20.
# print("\n\nAll even numbers from 1 to 20")
# for i in range(1,21):
#     if i % 2 == 0:
#         print(i,end=" ")

# # Print all odd numbers from 1 to 20.
# print("\n\nall odd numbers form the 1 to 20 range")
# for i in range(1,20):
#     if i % 2 != 0:
#         print(i,end=" ")

# # Take a number n and print numbers from 1 to n.
# print("\n\nwe will print numbers as much u want tell us one number")
# n = int(input("Enter an Number : "))
# for i in range(1,n+1):
#     print(i,end=" ")

# # Print the multiplication table of a given number.
# print("\n\nMultiflication table of given Number")
# num = int(input("Enter number : "))
# for i in range(1,11):
#     print(f"{num} * {i}  = {num*i}")     

# # Q9. Find the sum of numbers from 1 to 10.
# print("\n\nsum of Numbers from 1 to 10")
# sum = 0
# for i in range(1,10):
#     sum += i
# print("sum of 1 to 10 is : ",sum)

# # Q10. Take n as input and find the sum from 1 to n.
# print("\n\n Enter number of choice ")
# num = int(input("Enter an Number : "))
# sum = 0
# for i in range(1,num+1):
#     sum += i
# print("Sum of 1 to ",num,"is : ",sum)


# # Q7. Take a number n and print numbers from n to 1.
# print("\n\nTake a number n and print numbers from n to 1.")
# num = int(input("Enter an Number : "))
# for i in range(num,0,-1):
#     print(i,end=" ")

# # Q11. Find the sum of all even numbers from 1 to 20.
# print("\n\nFind the sum of all even numbers from 1 to 20.")
# sum = 0
# for i in range(1,21):
#     if i % 2 == 0:
#         sum = sum + 1
# print("sum of all even numbers from 1 to 20 =",sum)


# # Q12. Find the sum of all odd numbers from 1 to 20.
# print("Find the sum of all odd numbers from 1 to 20.")
# sum = 0
# for i in range(1,21):
#     if i % 2 != 0:
#         sum = sum + i
# print("Sum of all odd numbers from 1 to 20 = ",sum)


# # Q13. Count how many numbers are there from 1 to 100.
# print("Count how many numbers are there from 1 to 100.")
# sum = 0
# for i in range(1,101):
#     sum = sum+1

# print(sum)

# # Q14. Count how many even numbers are there from 1 to 50.
# print("Count how many even numbers are there from 1 to 50.")
# sum = 0
# for i in range(1,51):
#     if i % 2 == 0:
#         sum +=1
# print(sum)

# # Q15. Count how many odd numbers are there from 1 to 50.
# print("Count how many odd numbers are there from 1 to 50.")
# sum = 0
# for i in range(1,51):
#     if i % 2 != 0:
#         sum +=1
# print("odd numbers are there from 1 to 50 : ",sum)

# # print 5 * 
# print("printing 5 * in one by one")
# for i in range(5):
#     print("*")

# # print * on same line 
# print("printing * on same line")
# for i in range(5):
#     print("*",end="")

# # printing star pattern
# print("star pattern printing")
# for i in range(10):
#     print("*"*i)

# # Q19. Find the factorial of a number.
# print("The factorial of a number.")
# n = 5
# fact = 1
# for i in range(1,n+1):
#     fact = fact * i
# print("factorial of",n,"is",fact)
