# Integer to strings
def formatted(list_of_numbers):
    new_list = []
    for i in list_of_numbers:
        new_list.append(f"{i:.2f}")
    return new_list

my_list = [1.234, 0.3333, 0.11111, 3.446]
new_list = formatted(my_list)
print(new_list)

# Everything reversed
def everything_reversed(list_of_strings):
    new_list = []

    for i in list_of_strings[::-1]:
        new_list.append(i[::-1])
    return new_list

my_list = ["Hi", "there", "example", "one more"]
new_list = everything_reversed(my_list)
print(new_list)

# Most common character
def most_common_character(string):
    highest_count_char = 0
    character = ""
    for char in string:
        count = string.count(char)
        if count > highest_count_char:
              highest_count_char = count
              character = char
    return character

first_string = "abcdbde"
print(most_common_character(first_string))

second_string = "exemplaryelementary"
print(most_common_character(second_string))

# No vowels allowed
def no_vowels(string):
    for vowel in "aeiou":
        string = string.replace(vowel, "")
    return string    

my_string = "this is an example"
print(no_vowels(my_string))

# No shouting allowed
def no_shouting(list_of_strings):
    new_list = []
    for string in list_of_strings:
        if string.isupper() != True:
            new_list.append(string)
    return new_list

my_list = ["ABC", "def", "UPPER", "ANOTHERUPPER", "lower", "another lower", "Capitalized"]
pruned_list = no_shouting(my_list)
print(pruned_list)

# Neighbours in a list
def longest_series_of_neighbours(list_of_numbers):
    longest = 1
    series = 1
    previous_number = list_of_numbers[0]
    for number in list_of_numbers[1:]:
        if number == previous_number - 1 or number == previous_number + 1:
            series += 1
            if series > longest:
                longest = series
        else:
            series = 1
        previous_number = number
    return longest

my_list = [1, 2, 5, 7, 6, 5, 6, 3, 4, 1, 0]
print(longest_series_of_neighbours(my_list))
