# University of Karachi - Lab 02 Python Exercises

# ---------------------------------------------
# Exercise 1 (i)
# Calculate the volume of a cube and categorize it based on the volume
height = float(input("Enter height in cm: "))
width = float(input("Enter width in cm: "))
depth = float(input("Enter depth in cm: "))

volume = height * width * depth
print("Volume:", volume, "cm³")

if 1 <= volume <= 10:
    print("Extra Small")
elif 11 <= volume <= 25:
    print("Small")
elif 26 <= volume <= 75:
    print("Medium")
elif 76 <= volume <= 100:
    print("Large")
elif 101 <= volume <= 250:
    print("Extra Large")
elif volume >= 251:
    print("Extra-Extra Large")
else:
    print("Invalid volume")

# ---------------------------------------------
# Exercise 1 (ii)
# Worker efficiency based on hours
hours = float(input("\nEnter time taken by worker in hours: "))

if 2 <= hours <= 3:
    print("Highly efficient")
elif 3 < hours <= 4:
    print("Improve speed")
elif 4 < hours <= 5:
    print("Needs training")
elif hours > 5:
    print("Leave the company")
else:
    print("Invalid time")

# ---------------------------------------------
# Exercise 1 (iii)
# Simple authentication with case-insensitive password check
username = input("\nEnter username: ")
password = input("Enter password: ")

if password.lower() == "abc$123".lower():
    print("Welcome!")
else:
    print("I don’t know you.")

# ---------------------------------------------
# Exercise 2 (i)
# What would Python print?
print("\nExercise 2 (i):")
n = 3
while n >= 0:
    n -= 1
    print(n)

# ---------------------------------------------
# Exercise 2 (ii)
# Infinite loop warning example
# Uncomment below to see infinite loop (Ctrl+C to stop)
# n = 4
# while n > 0:
#     n += 1
#     print(n)

# ---------------------------------------------
# Exercise 2 (ii) - multiple tasks
clist = ['Canada', 'USA', 'Mexico', 'Australia']
print("\nList of countries:")
for country in clist:
    print(country)

# 1. Count from 0 to 100
print("\nCounting 0 to 100:")
for i in range(101):
    print(i, end=" ")
print()

# 2. Multiplication table 
print("\nMultiplication Table of 2:")
num =2
for i in range(11):
    print(f"{num} x {1} = {num*i}")
print()

# 3. Output numbers 1 to 10 backwards
print("Numbers 1 to 10 backwards:")
for i in range(10, 0, -1):
    print(i, end=" ")
print()

# 4. Even numbers to 10
print("\nEven numbers up to 10:")
for i in range(0, 11, 2):
    print(i, end=" ")
print()

# 5. Sum from 100 to 200
total = sum(range(100, 201))
print(f"\nSum from 100 to 200: {total}")

# ---------------------------------------------
# Exercise 2 (iii)

# 1. While loop to list countries
print("\nCountries listed using while loop:")
clist = ["Canada", "USA", "Mexico"]
index = 0
while index < len(clist):
    print(clist[index])
    index += 1

# 2. Difference between while and for loop
print("\nDifference between while and for loop:")
# - While loop: used when the number of iterations is not known.
# - For loop: used when the number of iterations is known or iterable.

# 3. Can you sum numbers in while loop?
print("\nSumming numbers 1 to 10 using while loop:")
i = 1
total = 0
while i <= 10:
    total += i
    i += 1
print("Total:", total)

# 4. Can a for loop be used inside a while loop?
print("\nYes, a for loop can be used inside a while loop:")
x = 1
while x < 6:
    for i in range(x):
        print(i,end=" ")
    print()
    
    x +=1
