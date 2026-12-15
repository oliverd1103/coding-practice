# Multiplication
limit = int(input("Please type in a number: "))
i = 1
while i <= limit:
    number = 1
    while number <= limit:
        print(f"{i} x {number} = {i * number}")
        number += 1
    i += 1

# First letters of words
sentence = input("Please type in a sentence: ")

print(sentence[0])

while True:
    index = sentence.find(" ")
    if index == -1:
        break
    print(sentence[index + 1])
    sentence = sentence[index + 1:]

# First letters of words - in operator
sentence = input("Please type in a sentence: ")

if len(sentence) > 0:
    print(sentence[0])

while " " in sentence:
    index = sentence.find(" ")
    print(sentence[index + 1])
    sentence = sentence[index + 1:]

# Factorial
while True:
    number = int(input("Please type in a number: "))
    if number <= 0:
        break

    i = 1
    product = 1
    while i <= number:
        product *= i
        i += 1
    print(f"The factorial of {number} is {product}")
print("Thanks and bye!")

# Flip the pairs
limit = int(input("Please type in a number: "))

i = 1
while i <= limit:
    if i + 1 <= limit:
        print(i + 1)
    print(i)
    i += 2

# Taking turns
limit = int(input("Please type in a number: "))

left = 1
right = limit

while left <= right:
    print(left)
    if left < right:
        print(right)
    left += 1
    right -= 1

# Seven Brothers
def seven_brothers():
    print("Aapo")
    print("Eero")
    print("Juhani")
    print("Lauri")
    print("Simeoni")
    print("Timo")
    print("Tuomas")

seven_brothers()

# The first character
def first_character(text):
     print(text[0])

# testing the function:
if __name__ == "__main__":
    first_character('python')
    first_character('yellow')
    first_character('tomorrow')
    first_character('heliotrope')
    first_character('open')
    first_character('night')

# Mean
def mean(x, y, z):
    print((x + y + z) / 3)

mean(5, 3, 1)
mean(10, 1, 1)

# Print many times
def print_many_times(text, times):
    i = 1
    while i <= times:
        print(text)
        i += 1

print_many_times("hi", 5)
print_many_times("All Pythons, except one, grow up", 3)

# A square of hashes
def hash_square(length):
    i = 1
    while i <= length:
        print("#" * length)
        i += 1

hash_square(3)
print()
hash_square(5)

# Chessboard
def chessboard(size):
    row = 0
    while row < size:
        col = 0
        line = ""
        while col < size:
            if (row + col) % 2 == 0:
                line += "1"
            else:
                line += "0"
            col += 1
        print(line)
        row += 1

chessboard(3)
print()
chessboard(6)

# A word squared
def squared(word, size):
    index = 0
    row = 0
    while row < size:
        col = 0
        line = ""
        while col < size:
            line += word[index]
            index += 1
            if index == len(word):
                index = 0
            col += 1
        print(line)
        row += 1

squared("ab", 3)