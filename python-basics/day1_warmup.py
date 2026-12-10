#minutes in a year
print()
print("Minutes in a year:")
print(365*24*60) # 365 days, 24 hours each day, 60 minutes each hour
print()

# print entered name, email, and nickname
name = input("What is your name?: ")
email = input("What is your email?: ")
nickname = input("What is your nickname?: ")
print("Hi there, " + name)
print("Your email: " + email)
print("Your nickname: " + nickname)

# combining values
result = 10 * 25
print("The result is: " + str(result))
print("The result is:", result)
print(f"The result is: {result}")
print()

# arithmetics
x = int(input("Enter x: "))
y = int(input("Enter y: "))
add = x + y
sub = x - y
multi = x * y
div = x / y
print(f"{x} + {y} = {add}")
print(f"{x} - {y} = {sub}")
print(f"{x} * {y} = {multi}")
print(f"{x} / {y} = {div}")
print()

# bmi calculator
height = float(input("Enter your height: "))
weight = float(input("Enter your weight: "))

bmi = weight / (height / 100) ** 2

print(f"Your BMI is: {bmi:.2f}")
print()

# number times five
num = int(input("Enter a number: "))

print(f"{num} times 5 is {num * 5}")
print()

# name and age
name = input("What is your name?: ")
year_born = int(input("Which year were you born?: "))
age = 2026 - year_born

print(f"Hi {name}, you will be {age} years old at the end of the year 2026.")
print()

# seconds in a day
days = int(input("How many days? "))
seconds = days * 24 * 60 * 60
print(f"Seconds in that many days: {seconds}")
print()

# product
product = 1

product *= int(input("First Number: "))
product *= int(input("Second Number: "))
product *= int(input("Third Number: "))

print(f"The product is {product}")
print()