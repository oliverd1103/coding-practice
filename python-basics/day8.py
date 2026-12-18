# Star-studded
string = input("Please type in a string: ")

for character in string:
    print(character)
    print("*")

# From negative to positive
integer = int(input("Please type in a positive integer: "))

for i in range((-1 * integer), integer + 1):
    if i != 0:
        print(i)

# List of stars
def list_of_stars(my_list):
    for number in my_list:
        print(number * "*")

list_of_stars([3, 7, 1, 1, 2])

# Anagrams
def anagrams(string1, string2):
    if sorted(string1) == sorted(string2):
        return True
    else:
        return False

print(anagrams("tame", "meta")) # True
print(anagrams("tame", "mate")) # True
print(anagrams("tame", "team")) # True
print(anagrams("tabby", "batty")) # False
print(anagrams("python", "java")) # False

# Palindromes
def palindromes(string):
    for i in range(len(string) // 2):
        if string[i] != string[-i - 1]:
            return False
    return True

while True:
    string = input("Please type in a palindrome: ")
    if palindromes(string):
        print(f"{string} is a palindrome!")
        break
    print("That wasn't a palindrome.")

# Palindromes - variation
def palindromes(string):
    return string == string[::-1]

while True:
    string = input("Please type in a palindrome: ")
    if palindromes(string):
        print(f"{string} is a palindrome!")
        break
    print("That wasn't a palindrome.")

# The sum of positive numbers
def sum_of_positives(my_list):
    sum = 0
    for i in my_list:
        if i > 0:
            sum += i
    return sum

my_list = [1, -2, 3, -4, 5]
result = sum_of_positives(my_list)
print("The result is", result)

# Even numbers
def even_numbers(numbers):
    evens = []
    for i in numbers:
        if i % 2 == 0:
            evens.append(i)
    return evens

my_list = [1, 2, 3, 4, 5]
new_list = even_numbers(my_list)
print("original", my_list)
print("new", new_list)

# The sum of lists
def list_sum(list_a, list_b):
    combined_list = []
    for i in range(len(list_a)):
        combined_list.append(list_a[i] + list_b[i])
    return combined_list

a = [1, 2, 3]
b = [7, 8, 9]
print(list_sum(a, b)) # [8, 10, 12]

# Distinct numbers
def distinct_numbers(numbers):
    magnitude = []
    sorted_numbers = sorted(numbers)
    for i in sorted_numbers:
        if i not in magnitude:
            magnitude.append(i)
    return magnitude

my_list = [3, 2, 2, 1, 3, 3, 1]
print(distinct_numbers(my_list)) # [1, 2, 3]

# The length of the longest in the list
def length_of_longest(list_of_strings):
    length = 0
    for i in list_of_strings:
        if len(i) > length:
            length = len(i)
    return length

my_list = ["first", "second", "fourth", "eleventh"]

result = length_of_longest(my_list)
print(result)

# The shortest in the list
def shortest(list_of_strings):
    shortest_word = list_of_strings[0]
    for i in list_of_strings:
        if len(i) < len(shortest_word):
            shortest_word = i
    return shortest_word

my_list = ["first", "second", "fourth", "eleventh"]

result = shortest(my_list)
print(result)

# All the longest in the list
def all_the_longest(list_of_strings):
    max_length = 0
    for word in list_of_strings:
        if len(word) > max_length:
            max_length = len(word)

    result = []
    for word in list_of_strings:
        if len(word) == max_length:
            result.append(word)

    return result

my_list = ["adele", "mark", "dorothy", "tim", "hedy", "richard"]

result = all_the_longest(my_list)
print(result) # ['dorothy', 'richard']