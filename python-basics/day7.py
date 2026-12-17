# Change the value of an item
list_1 = [1, 2, 3, 4, 5]
while True:
    i = int(input("Index: "))
    if i == -1:
        break
    new_value = int(input("New value: "))
    list_1[i] = new_value
    print(list_1)

# Add items to a list
items = []
i = 1
num_of_items = int(input("How many items: "))
while i <= num_of_items:
    value_of_item = int(input(f"Item {i}: "))
    items.append(value_of_item)
    i += 1
print(items)

# Addition and removal
list = []
i = 1
print(f"The list is now: {list}")
while True:
    choice = input("a(d)d, (r)emove or e(x)it: ")
    if choice == "x":
        break
    elif choice == "d":
        if 1 in list:
            list.append(i + 1)
            i += 1
        else:
            i = 1
            list.append(i)
        print(f"The list is now: {list}")
    else:
        list.remove(i)
        i -= 1
        print(f"The list is now: {list}")
print("Bye!")

# Addition and removal - simplified
items = []

while True:
    print(f"The list is now: {items}")
    choice = input("a(d)d, (r)emove or e(x)it: ")

    if choice == "x":
        break
    elif choice == "d":
        items.append(len(items) + 1)
    elif choice == "r":
        items.pop()

print("Bye!")

# Same word twice
list_of_words = []
num_of_words = 0

while True:
    word = input("Word: ")
    if word in list_of_words:
        break
    list_of_words.append(word)
    num_of_words += 1
print(f"You typed in {num_of_words} different words.")

# List twice
my_list = []

while True:
    item = int(input("New item: "))
    if item == 0:
        break
    my_list.append(item)
    print(f"The list now: {my_list}")
    print(f"The list in order: {sorted(my_list)}")

print("Bye!")

# The length of a list
def length(my_list: list):
    length_of_list = len(my_list)
    return length_of_list

my_list = [1, 2, 3, 4, 5]
result = length(my_list)
print("The length is", result)

# the list given as an argument doesn't need to be stored in any variable
result = length([1, 1, 1, 1])
print("The length is", result)

# Arithmetic mean
def mean(my_list: list) -> float:
    return sum(my_list) / len(my_list)

my_list = [1, 2, 3, 4, 5]
result = mean(my_list)
print("mean value is", result)

# The range of a list
def range_of_list(my_list: list[int]) -> int:
    return max(my_list) - min(my_list)

my_list = [1, 2, 3, 4, 5]
result = range_of_list(my_list)
print("The range of the list is", result)