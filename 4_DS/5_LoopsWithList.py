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

print()
# enumerate() — Get index and value together
# Normally, to get the index and value from a list, we use:
new_fruits = ["Apple", "Mango", "Banana"]
for index in range(len(new_fruits)):
    print(index, new_fruits[index])

# we can do like this for the above index with value printing
print()
for index, new_fruits in enumerate(new_fruits, start=1):
    print(index, new_fruits)        # the index will starts from 1-one not from the 0-zero
# befor       after(with enumerate(list_name, index_start = 1))
# 0 Apple     1 Apple
# 1 Mango     2 Mango
# 2 Banana    3 Banana