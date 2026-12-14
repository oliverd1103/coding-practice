# Print even numbers 2-30
number = 2

while number <= 30:
    print(number)
    number += 2

print("Execution finished.")

# Fix the code: Countdown
print("Are you ready?")
number = int(input("Please type in a number: "))

while number > 0:
    print(number)
    number -= 1
    
print("Now!")

# Numbers
limit = int(input("Please enter a number: "))
number = 1

while limit > 0 and number < limit:
    print(number)
    number += 1

print("Execution finished.")

# Powers of two
limit = int(input("Upper limit: "))
number = 1

while limit > 0 and number <= limit:
    print(number)
    number *= 2

print("Execution finished.")

# Powers of base n
limit = int(input("Upper limit: "))
base = int(input("Base: "))
number = 1

while limit > 0 and number <= limit:
    print(number)
    number *= base

print("Execution finished.")

# The sum of consecutive numbers, version 1
limit = int(input("Limit: "))
number = 1
sum = 0

while sum < limit:
    sum += number
    number += 1

print(sum)

# The sum of consecutive numbers, version 2
limit = int(input("Limit: "))
number = 1
sum = 0
consecutive_sum = []

while sum < limit:
    consecutive_sum.append(str(number))
    sum += number
    number += 1

print(f"{' + '.join(consecutive_sum)} = {sum}")

# String multiplied
s = input("Please type in the string: ")
amount = int(input("Please type in the amount: "))
print(s*amount)

# The longer string
string_one = input("Please type in string 1: ")
string_two = input("Please type in string 2: ")

if len(string_one) > len(string_two):
    print(f"{string_one} is longer")
elif len(string_two) > len(string_one):
    print(f"{string_two} is longer")
else:
    print("The strings are equally long")

# End to beginning
input_s = input("Please type in a string: ")
index = 0

while index < len(input_s):
    print(input_s[-index - 1])
    index += 1

# End to beginning - Simplified
text = input("Please type in a string: ")

for char in reversed(text):
    print(char)

# Second and second to last characters
string = input("Please type in a string: ")

if string[1] == string[-2]:
    print(f"The second and the second to last characters are {string[1]}")
else:
    print("The second and the second to last characters are different")

# A line of hashes
width = int(input("Width: "))
print("#" * width)

# A rectangle of hashes
width = int(input("Width: "))
height = int(input("Height: "))

while height > 0:
    print("#" * width)
    height -= 1

# Underlining
while True:
    string = input("Please type in a string: ")
    if string == "":
            break
    print(string)
    print("-" * len(string))

# Right-aligned
string = input("Please type in a string: ")

if len(string) < 20:
    print("*" * (20 - len(string)) + string)
else:
    print(string)

# Substrings, part 1
string = input("Please type in a string: ")
index = 1
while index <= len(string):
    print(string[:index])
    index += 1

# Substrings, part 2
string = input("Please type in a string: ")
index = len(string) - 1
while index >= 0:
    print(string[index:])
    index -= 1

# Does it contain vowels
string = input("Please type in a string: ")

if "a" in string:
    print("a found")
else:
    print("a not found")

if "e" in string:
    print("e found")
else:
    print("e not found")

if "o" in string:
    print("o found")
else:
    print("o not found")

# Does it contain vowels - Simplified
string = input("Please type in a string: ")

for vowel in "aeo":
    print(f"{vowel} found" if vowel in string else f"{vowel} not found")

# Find the first substring
word = input("Please type in a word: ")
char = input("Please type in a character: ")

index = word.find(char)
if index >= 0 and index <= len(word) - 3:
    print(word[index:(index + 3)])

# Find all the substrings
word = input("Please type in a word: ")
char = input("Please type in a character: ")

while True:
    index = word.find(char)
    if index == -1 or index > len(word) - 3:
        break
    print(word[index:(index + 3)])
    word = word[index + 1:]

# The second occurrence
word = input("Please type in a word: ")
sub = input("Please type in a substring: ")

first_index = word.find(sub)
second_index = -1

if first_index != -1:
    second_index = word.find(sub, first_index + len(sub))

if second_index != -1:
    print(f"The second occurrence of the substring is at index {second_index}.")
else:
    print("The substring does not occur twice in the string.")


