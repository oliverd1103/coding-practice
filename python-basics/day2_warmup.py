# Orwell
# date = int(input("Please type in a number: "))

# if date == 1984:
#     print("Orwell")

# print("Finished execution.")

#Absolute Value
# num = int(input("Please type in a number: "))

# if num < 0:
#     print(f"The absolute value of {num} is {num * -1}.")
# else:
#     print(f"The asolute value of {num} is {num}.")

# Calculator
# num1 = int(input("Number 1: "))
# num2 = int(input("Number 2: "))
# operation = (input("Operation: "))

# if operation == "add":
#     print(f"{num1} + {num2} = {num1 + num2}")
# if operation == "multiply":
#     print(f"{num1} * {num2} = {num1 * num2}")
# if operation == "subtract":
#     print(f"{num1} - {num2} = {num1 - num2}")
# if operation == "divide":
#     print(f"{num1} / {num2} = {num1 / num2}")

# Quadratic Equation
# from math import sqrt

# a = int(input("Value of a: "))
# b = int(input("Value of b: "))
# c = int(input("Value of c: "))

# print(f"The roots are {(-b + sqrt((b ** 2) - 4 * a * c)) / (2 * a)} and {(-b - sqrt((b ** 2) - 4 * a * c)) / (2 * a)}")

# Fix the syntax
# number = int(input("Please type in a number: "))
# if number > 100:
#     print("The number was greater than one hundred")
#     number -= 100
#     print("Now its value has decreased by one hundred")
#     print(f"Its value is now {number}")

# print(f"{number} must be my lucky number!")
# print("Have a nice day!")

# Number of Characters
# word = input("Please type in a word: ")

# if len(word) > 1:
#     print(f"There are {len(word)} letters in the word {word}.")

# print("Thanks!")

# Typecasting
# num = float(input("Please type in a floating point number: "))

# print(f"Integer part: {int(num)}")
# print(f"Decimal part: {num - int(num)}")

# Greater than or equal to
# num1 = int(input("Please type in the first number: "))
# num2 = int(input("Please type in another number: "))

# if num1 > num2:
#     print(f"The greater number was: {num1}")
# elif num2 > num1:
#     print(f"The greater number was: {num2}")
# elif num1 == num2:
#     print(f"The numbers are equal!")

# Alphabetically last
word1 = input("Please type in the 1st word: ")
word2 = input("Please type in the 2nd word: ")

if word1 < word2:
    print(f"{word2} comes alphabetically last.")
elif word2 < word1:
    print(f"{word1} comes alphabetically last.")
else:
    print("You gave the same word twice")




