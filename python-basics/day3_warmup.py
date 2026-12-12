# Age Check
age = int(input("What is your age?: "))

if age <= 0:
    print("That must be a mistake.")
elif age > 0 and age <= 5:
    print("I suspect you can't write quite yet...")
else:
    print(f" Ok, you're {age} years old")

# Leap Year
year = int(input("Please type in a year: "))

if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("That year is a leap year.")
        else:
           print("That year is not a leap year.")
    else:
        print("That year is a leap year.")
else:
    print("That year is not a leap year.")

# Gift tax calculator
gift_value = int(input("Value of gift: "))
if gift_value < 5000:
    print("No Tax!")
elif gift_value >= 5000 and gift_value < 25000:
    print(f"Amount of tax: {100 + (gift_value - 5000) * 0.08} euros")
elif gift_value >= 5000 and gift_value < 55000:
    print(f"Amount of tax: {1700 + (gift_value - 25000) * 0.1} euros")
elif gift_value >= 55000 and gift_value < 200000:
    print(f"Amount of tax: {4700 + (gift_value - 55000) * 0.12} euros")
elif gift_value >= 200000 and gift_value < 1000000:
    print(f"Amount of tax: {22100 + (gift_value - 200000) * 0.15} euros")
elif gift_value >= 1000000:
    print(f"Amount of tax: {142100 + (gift_value - 1000000) * 0.17} euros")

# Gift tax simplified
def calculate_gift_tax(gift_value: int) -> float:
    brackets = [
        (1_000_000, 142_100, 0.17),
        (200_000,    22_100, 0.15),
        (55_000,      4_700, 0.12),
        (25_000,      1_700, 0.10),
        (5_000,         100, 0.08),
    ]

    for lower_limit, base_tax, rate in brackets:
        if gift_value >= lower_limit:
            return base_tax + (gift_value - lower_limit) * rate

    return 0.0

gift_value = int(input("Value of gift: "))
tax = calculate_gift_tax(gift_value)

if tax == 0:
    print("No Tax!")
else:
    print(f"Amount of tax: {tax} euros")

# Shall we continue
while True:
    keep_going = input("Shall we continue? ")
    if keep_going == "no":
        break
    print("Continuing on...")

print("okay then, bye")

# Countdown
number = 5
print("Countdown!")
while True:
    print(number)
    number -= 1
    if number == 0:
        break

print("Now!")

# PIN and number of attempts
attempts = 0

while True:
    pin = input("PIN: ")
    attempts += 1

    if pin == "4321":
        success = True
        break

    print("Incorrect... try again.")

print("Correct PIN entered!")
print(f"It took you {attempts} attempts.")

# Story
story = ""
previous_word = ""

while True:
    word = input("Please type in a word: ")
    
    if word == "end" or word == previous_word:
        break

    story += word + " "
    previous_word = word

print(story)

#Working with numbers
print("Please type in integer numbers. Type in 0 to finish.")
number_of_inputs = 0
sum = 0
positives = 0
negatives = 0

while True:
    num = int(input("Number: "))

    if num == 0:
        break

    number_of_inputs += 1
    sum += num

    if num > 0:
        positives += 1
    else:
        negatives += 1

print(f"Numbers typed in: {number_of_inputs}")
print(f"Sum: {sum}")
print(f"Mean: {sum / number_of_inputs}")
print(f"Postive numbers: {positives}")
print(f"Negative numbers: {negatives}")
