# Lab:
import math
# 	- write a program that prints hello world
print("Hello World")

# 	- application to take a number in binary form from the user, and print it as a decimal
# while True :
#     try:
#         binary_str = input("Enter a binary number: ")
#         decimal_num = int(binary_str, 2)
#         print(f"Decimal value: {decimal_num}")
#         break
#     except ValueError:
#         print("Invalid binary number")


# # 	- write a function that takes a number as an argument and if the number
# # 		divisible by 3 return "Fizz" and if it is divisible by 5 return "buzz" and if is is
# # 		divisible by both return "FizzBuzz"
# def fizzbuzz(number):
#     while True:
#         try:
#             num = int(number)
#             break
#         except ValueError:
#             number = input("Invalid input. Please enter a valid number: ")
#     if num % 3 == 0 and num % 5 == 0:
#         print("FizzBuzz")
#     elif num % 3 == 0:
#         print("Fizz")
#     elif num % 5 == 0:
#         print("buzz")
#     else:
#         print("NoFizzNoBuss")

# fizzbuzz("ss")

# 	- Ask the user to enter the radius of a circle print its calculated area and circumference
# while True :
#     try:
#         radius = float(input("Enter radius :"))
#         print (F"Area = {math.pi * radius *radius}")
#         break
#     except ValueError:
#         print("Invalid Input")
# 	- Ask the user for his name then confirm that he has entered his name (not an empty string/integers). then proceed to ask him for his email and print all this data
while True:
    name = input("Enter your name: ").strip()
    if name and not name.isdigit():
        break
    print("Invalid name. Please enter a valid name (not empty or numbers).")

email = input("Enter your email: ").strip()
print(f"Name: {name}, Email: {email}")

# 	- Write a program that prints the number of times the substring 'iti' occurs in a string
# text = input("Enter a string: ")
# count = text.lower().count('iti')
# print(f"The substring 'iti' occurs {count} times.")