# Lab #01: Exploring Python String Methods using dir() and help()

# Question 1:
# How can you see what methods are available for a string in Python?
# Answer:
# Use the dir() function on a string object.
s = 'abc'
print("Available methods for string 's':")
print(dir(s))  # Shows all methods for the string object


# Question 2:
# How can you learn what a specific method does?
# Answer:
# Use the help() function with a method.
print("\nHelp for s.find method:")
help(s.find)  # Shows documentation for the 'find' method


# Question 3:
# What does the find() method do?
# Answer:
# The find() method searches for a substring in the string.
# It returns the lowest index where the substring is found or -1 if not found.
print("s.find('b') returns:", s.find('b'))  # Output: 1 (index of 'b' in 'abc')
print("s.find('x') returns:", s.find('x'))  # Output: -1 (not found)


# Question 4:
# Which methods should you try from the list returned by dir()?
# Answer:
# Try methods that do NOT have double underscores (e.g., __add__).
# Focus on user-friendly methods like:
# capitalize(), center(), count(), endswith(), find(),
# isalpha(), isdigit(), islower(), isupper(), replace(),
# split(), strip(), title(), upper(), lower()

sample = "hello world"


print("Uppercase:")
print(sample.upper())            # "HELLO WORLD"

print("\nTitle Case:")
print(sample.title())            # "Hello World"

print("\nReplace 'world' with 'Python':")
print(sample.replace("world", "Python"))  # "hello Python"

print("\nSplit:")
print(sample.split())                # ['hello', 'world']

print("\nIs Alpha:")
print(sample.isalpha())           # False (contains space)

print("\nIs Lowercase:")
print(sample.islower())           # True

print("\nCapitalize:")
print(sample.capitalize())        # "Hello world"

print("\nEndswith 'world':")
print(sample.endswith('world'))  # True

print("\nCount of 'l':")
print(sample.count('l'))         # 3

print("\nCenter with padding:")
print(sample.center(20, '-'))    # Centered with '-'

print("\nStrip whitespace:")
print(sample.strip())            # "hello world"


# Exercise Python input /output Basic operations 
""""
(i)Write a Python program to swap 4 variables values (input four values. 
Sample input: 
Before swapping 
a=2,b=56,c=78,d=9 
After Swapping 
a=,9,b=78,c=56,d=2
"""
a=2
b=56
c=78
d=9 
a,d = d,a
b,c = c,b

""""
(ii) Write a Python program to convert temperatures to and from celsius, 
Fahrenheit. 
Formula : c/5 = f-32/9 
Expected Output : 
Enter temp in Celsius: 60°C 
Temperature in Fahrenheit is :140 
"""
temp = eval(input("Enter Temperature in Celsius: "))
f = (temp * (9/5)) + 32
print(f)


# Lab Exercise: Lists

# (i) Exploring List Functions

# Question 1:
# How can you see what methods are available for a list in Python?
# Answer:
# Use the dir() function on the list class.
print("Available methods for list:")
print(dir(list))


# Question 2:
# How can you learn what a specific list method does?
# Answer:
# Use the help() function with a method.
print("\nHelp on list.reverse:")
help(list.reverse)  # Info: reverse the list in place


# Question 3:
# What does the reverse() method do?
# Answer:
# It reverses the list *in place* (modifies the original list).
lst = ['a', 'b', 'c']
print("\nOriginal list:")
print(lst)

lst.reverse()
print("Reversed list:")
print(lst)


# Question 4:
# Which methods should you try from the list returned by dir()?
# Answer:
# Ignore names with underscores. Try useful ones like:
# append(), count(), extend(), index(), insert(), pop(), remove(), reverse(), sort()

print("\nTrying out different list methods:")
sample_list = [3, 1, 4, 1, 5, 9]

print("Original list:")
print(sample_list)

print("\nAppending 2:")
sample_list.append(2)
print(sample_list)

print("\nCount of 1:")
print(sample_list.count(1))

print("\nInserting 10 at index 2:")
sample_list.insert(2, 10)
print(sample_list)

print("\nPopping last element:")
print(sample_list.pop())
print(sample_list)

print("\nRemoving 4:")
sample_list.remove(4)
print(sample_list)

print("\nReversing the list:")
sample_list.reverse()
print(sample_list)

print("\nSorting the list:")
sample_list.sort()
print(sample_list)


# (ii) Count strings with same first and last character and length >= 2

# Question:
# Write a Python program to count the number of strings where the string length is 2 or more
# and the first and last characters are the same.

# Sample Input:
words = ['abc', 'xyz', 'aba', '1221']

# Expected Output: 2

# Explanation:
# 'aba' and '1221' both have len >= 2 and first == last.

print("\n\nCounting matching strings:")
def match_ends(word_list):
    count = 0
    for word in word_list:
        if len(word) >= 2 and word[0] == word[-1]:
            count += 1
    return count

print("Sample List:", words)
print("Expected Result:", match_ends(words))  # Output: 2





# Lab Exercise: Dictionaries

# (i) Exploring Dictionary Functions

# Question 1:
# How can you see what methods are available for a dictionary in Python?
# Answer:
# Use the dir() function on the dict class.
print("Available methods for dictionaries:")
print(dir(dict))


# Question 2:
# How can you learn what a specific dictionary method does?
# Answer:
# Use the help() function with a method.
print("\nHelp on dict.get:")
help(dict.get)  # Get the value for key, return None if key doesn't exist


# Question 3:
# Which dictionary methods should you try?
# Answer:
# Ignore methods with underscores.
# Try useful ones like: keys(), values(), items(), get(), update(), pop(), popitem(), clear()

print("\nTrying out different dictionary methods:")
d = {'a': 1, 'b': 2, 'c': 3}

print("Original dictionary:")
print(d)

print("\nGet value for key 'b':")
print(d.get('b'))  # Output: 2

print("\nKeys in dictionary:")
print(d.keys())  # Output: dict_keys(['a', 'b', 'c'])

print("\nValues in dictionary:")
print(d.values())  # Output: dict_values([1, 2, 3])

print("\nItems in dictionary:")
print(d.items())  # Output: dict_items([('a', 1), ('b', 2), ('c', 3)])

print("\nUpdate dictionary with {'d': 4}:")
d.update({'d': 4})
print(d)

print("\nPop key 'a':")
d.pop('a')
print(d)

print("\nPop last inserted item (popitem):")
d.popitem()
print(d)

print("\nClear the dictionary:")
d.clear()
print(d)  # Output: {}


# (ii) Concatenate the following dictionaries to create a new one

# Question:
# Write a Python script to concatenate the following dictionaries into one.

# Sample Input:
dic1 = {1: 10, 2: 20}
dic2 = {3: 30, 4: 40}
dic3 = {5: 50, 6: 60}

# Expected Output:
# {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

print("\n\nConcatenating multiple dictionaries:")

# Method 1: Using update()
result = {}
for d in (dic1, dic2, dic3):
    result.update(d)

print("Concatenated Dictionary (using update):")
print(result)



# Lab Exercise: List Comprehensions

# (i) Generate a lowercased version of each string that has length greater than five.

# Question:
# How do you write a list comprehension that lowercases only those strings whose length > 5?

# Sample Input:
words = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow', 'Teapink']

# Answer:
# Use list comprehension with condition: len(word) > 5

print("Original list:")
print(words)

lowercased_filtered = [word.lower() for word in words if len(word) > 5]

print("\n(i) Lowercased strings with length > 5:")
print(lowercased_filtered)
# Expected Output: ['yellow', 'teapink']


# (ii) Remove the 0th, 4th and 5th elements from a list

# Question:
# How do you remove elements at index 0, 4, and 5 from a list?

# Sample Input:
colors = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow', 'Teapink']

# Expected Output:
# ['Green', 'White', 'Black']

# Answer:
# Use list comprehension to include only items not at indices 0, 4, and 5

print("\nOriginal list for index removal:")
print(colors)

indexes_to_remove = {0, 4, 5}
filtered_colors = [color for i, color in enumerate(colors) if i not in indexes_to_remove]

print("\n(ii) List after removing 0th, 4th, and 5th elements:")
print(filtered_colors)
# Expected Output: ['Green', 'White', 'Black']






# Final Exercise Lab 01 

# Task 1: Introduction
print("WELCOME TO PYTHON SUPERMARKET BILLING SYSTEM")
print("This simple system allows a cashier to manage items and calculate total bill.\n")

# Task 2: Terminal
# (The whole interaction takes place in the terminal/console)

# Task 3: Python Interpreter
# (This script is executed line-by-line by Python interpreter)

# Task 4: Variables
store_name = "Python Supermarket"
tax_rate = 0.05
print("Store:", store_name)
print("Tax Rate:", tax_rate * 100, "%\n")

# Task 5: Operators
price1 = 100
price2 = 50
total_price = price1 + price2
discount = 10
final_price = total_price - discount
print("Example Calculation: Total =", total_price, ", After Discount =", final_price, "\n")

# Task 6: Dictionary usage
items = {
    "apple": 100,
    "banana": 50,
    "milk": 80,
    "bread": 60
}
print("Available Items & Prices:")
for item, price in items.items():
    print(f"- {item}: Rs. {price}")
print()

# Task 7: Lists and Tuples
cart = []                       # List for purchased items
categories = ("Fruits", "Dairy", "Bakery")  # Tuple
print("Item Categories (example of tuple):", categories, "\n")

# Task 8 & 10: Conditional Statements + While Loop + User Input
print("Add items to your cart. Type 'done' when finished.\n")
while True:
    choice = input("Enter item name: ").lower()
    if choice == 'done':
        break
    elif choice in items:
        cart.append(choice)
        print(f"{choice} added to cart.")
    else:
        print("Item not found. Try again.")

# Task 9: For Loop
print("\n--- Bill Summary ---")
subtotal = 0
for item in cart:
    print(f"{item} - Rs. {items[item]}")
    subtotal += items[item]

# Using Operators Again
tax = subtotal * tax_rate
grand_total = subtotal + tax

# Task 8 (again): Conditional
if grand_total >= 500:
    print("Congratulations! You get a Rs.50 discount.")
    grand_total -= 50

print(f"\nSubtotal: Rs.{subtotal}")
print(f"Tax (5%): Rs.{tax:.2f}")
print(f"Total Payable: Rs.{grand_total:.2f}")

print("\nThank you for shopping with", store_name)
