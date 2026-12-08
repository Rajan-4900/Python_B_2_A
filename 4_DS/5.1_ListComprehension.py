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

print()

# List Comprehension with an operation
# Suppose we want to multiply every number by 2.
num = [1,2,3,4,5]
result = []
for numb in num :
    result.append(numb * 2)
print(result)

# with List comprehension:
numbs = [1,2,3,4,5]
results = [nums * 2 for nums in numbs]
print(result)

print()
# List Comprehension with if condition
# We can also filter values using an if condition.
# Example: Get only even numbers.
integer = [1,2,3,4,5,6,7,8,9,10]
resultEven = [ev % 2 == 0 for ev in integer]
print(resultEven)

resultEv = [evn for evn in integer if evn % 2 == 0]
print(resultEv)

print()
# List Comprehension with if-else
# We can use if-else to decide what value should be added to the new list.

# [ value_if_true  if  condition  else  value_if_false  for  item  in  iterable ]

num1 = [1,2,3,4,5,6,7,8,9,10]
result1 = ["Even" if nums1 % 2 == 0 else "Odd" for nums1 in num1]
print(result1)