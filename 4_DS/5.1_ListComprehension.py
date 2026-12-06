# What is List Comprehension?
# List comprehension is a shorter way to create a new list using a loop.

# A. Normal for loop
# Suppose we want to create a list containing numbers from 1 to 5.
number = []
for i in range(1, 6) :
    number.append(i)
print(number)

# B. Using List Comprehension
# We can write the same code in just one line:

# new_list = [expression for item in iterable]
#  numbers = [      i    for   i  in   range(1, 6) ]

# expression → what we want to store.
# item → each value from the loop.
# iterable → list, range, tuple, etc.

numbers = [i for i in range(1, 6)]
print(numbers)