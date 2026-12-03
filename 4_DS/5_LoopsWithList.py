# Loop through a List
# We can use a for loop to access each item in a list one by one.
fruits = ["Apple", "Mango", "Banana", "Orange"]
for fruit in fruits :
    print(fruit)
# The loop stops when all items are completed.

print()
# Loop through a List with Index
# What if we want to print both the index and the value?
for i in range(len(fruits)) :
    print(i, fruits[i])

print()
numbers = [10, 20, 30, 40]
for num in numbers:
    print(num * 2)
# output : 20, 40, 60, 80