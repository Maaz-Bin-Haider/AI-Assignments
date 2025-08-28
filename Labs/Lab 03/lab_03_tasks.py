# ===============================
# Exercise 1
# ===============================

# I. A Python program to square and cube every number in a given list of integers using Lambda.

numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, numbers))
cubes = list(map(lambda x: x**3, numbers))

print("Original:", numbers)
print("Squares:", squares)
print("Cubes:", cubes)

# II. A Python program to find if a given string starts with a given character using Lambda.

starts_with = lambda s, ch: s.startswith(ch)

print("\nDoes 'Karachi' start with 'K'?", starts_with("Karachi", "K"))
print("Does 'Python' start with 'p'?", starts_with("Python", "p"))

# III. A Python program to extract year, month, date and time using Lambda.

from datetime import datetime

now = datetime.now()

get_year = lambda dt: dt.year
get_month = lambda dt: dt.month
get_day = lambda dt: dt.day
get_time = lambda dt: dt.strftime("%H:%M:%S")

print("\nYear:", get_year(now))
print("Month:", get_month(now))
print("Day:", get_day(now))
print("Time:", get_time(now))


# ===============================
# Exercise 2
# ===============================

# I. Store each city’s name, population, and mayor in a file entered by the user

def store_city_info():
    num = int(input("\nEnter number of cities: "))
    with open("cities.txt", "w") as f:
        for _ in range(num):
            name = input("Enter city name: ")
            population = input("Enter population: ")
            mayor = input("Enter mayor name: ")
            f.write(f"{name},{population},{mayor}\n")


# store_city_info()

# II. Create a data file student.txt and append the message “Now we are AI students”

with open("student.txt", "a") as file:
    file.write("Now we are AI students\n")

print("\nAppended message to student.txt.")


# ===============================
# Exercise 3: Plan on Python Modules
# ===============================

# 1. Importing modules like math, random, sys

import math
import random
import sys

print("\nMath sqrt(16):", math.sqrt(16))
print("Random int between 1 and 100:", random.randint(1, 100))
print("Python version:", sys.version)

# 2. Importing specific functions

from math import pi, cos
print("Value of pi:", pi)
print("Cosine of 0:", cos(0))

# 3. Using alias for modules/functions

import math as maths
from math import sqrt as squareroot

print("Maths.sqrt(25):", maths.sqrt(25))
print("Squareroot(36):", squareroot(36))

# 4. time module

import time

print("\nCurrent time (seconds):", time.time())
print("Current time (readable):", time.ctime())
print("Sleeping for 1 second...")
time.sleep(1)
print("Awake!")

# 5. glob module

import glob

print("\nAll Python files in current directory:", glob.glob("*.py"))

# 6. random module - more examples

sample_list = [10, 20, 30, 40, 50]
print("\nRandom float:", random.random())
print("Original list:", sample_list)
random.shuffle(sample_list)
print("Shuffled list:", sample_list)
print("Random sample of 2 elements:", random.sample(sample_list, 2))
