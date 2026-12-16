# Line
def line(length, character):
    if character == "":
        print(length * "*")
    else:
        print(length * character[0])

line(7, "%")
line(10, "LOL")
line(3, "")

# A box of hashes
def line(length, character):
    if character == "":
        print(length * "*")
    else:
        print(length * character[0])

def box_of_hashes(height):
    i = 0
    while i < height:
        line(10, "#")
        i += 1

box_of_hashes(5)
print()
box_of_hashes(2)

# A square of hashes
def square_of_hashes(length):
    i = 0
    while i < length:
        line(length, "#")
        i += 1

square_of_hashes(5)
print()
square_of_hashes(3)

# A square
def square(length, character):
    i = 0
    while i < length:
        line(length, character)
        i += 1

square(5, "*")
print()
square(3, "o")

# A triangle
def triangle(length):
    i = 0
    while i < length:
        line(i + 1, "#")
        i += 1

triangle(6)

# A shape
def shape(size_1, char_1, size_2, char_2):
    i = 0
    while i < size_1:
        line(i + 1, char_1)
        i += 1
    i = 0
    while i < size_2:
        line(size_1, char_2)
        i += 1

shape(5, "X", 3, "*")
print()
shape(2, "o", 4, "+")
print()
shape(3, ".", 0, ",")

# A spruce
def spruce(size):
    print("a spruce!")
    row = "*"
    spaces = size - 1
    while spaces >= 0:
        print(" " * spaces + row)
        row += "**"
        spaces -= 1
    print(" " * (size - 1) + "*")   

spruce(3)
print()
spruce(5)

# The greatest number
def greatest_number(x, y, z):
    if x > y and x > z:
        return x
    elif y > x and y > z:
        return y
    elif z > x and z > y:
        return z
    else:
        return x

print(greatest_number(3, 4, 1))
print(greatest_number(99, -4, 7))
print(greatest_number(0, 0, 0))

# Same characters
def same_chars(string, index_1, index_2):
    if index_2 > len(string):
        return False
    elif string[index_1] == string[index_2]:
        return True
    else:
        return False

# same characters m and m
print(same_chars("programmer", 6, 7)) # True

# different characters p and r
print(same_chars("programmer", 0, 4)) # False

# the second index is not within the string
print(same_chars("programmer", 0, 12)) # False

# First, second and last words
def first_word(sentence):
    space = sentence.find(" ")
    return sentence[0:space]
def second_word(sentence):
    space_1 = sentence.find(" ")
    sentence = sentence[space_1 + 1:]
    space_2 = sentence.find(" ")
    if space_2 == -1:
        return sentence
    return sentence[0:space_2]
def last_word(sentence):
    while " " in sentence:
        space = sentence.find(" ")
        sentence = sentence[space + 1:]
    return sentence
    
sentence = "it was a dark and stormy python"

print(first_word(sentence))
print(second_word(sentence))
print(last_word(sentence))