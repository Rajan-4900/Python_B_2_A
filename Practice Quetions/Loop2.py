numbers = [12, 7, 20, 15, 8, 3, 25, 10]

# Write a Python program using a for loop to perform the following tasks:
# 1. Print each number one by one.
# 2. Count how many numbers are even.
# 3. Count how many numbers are odd.
# 4. Calculate the sum of all even numbers.
# 5. Calculate the sum of all odd numbers.
# 6. Calculate the total sum of all numbers.
even_count = 0
odd_count = 0
even_sum = 0
odd_sum = 0
total = 0

for num in numbers :
    print(f"numbers :{num}")

    if num % 2 == 0 :
        even_count += 1
        even_sum += num
    else :
        odd_count += 1
        odd_sum += num
    
    total += num
    
print(f"Total Even Numbers : {even_count}")
print(f"Total Odd Number : {odd_count}")
print(f"Sum Of Even : {even_sum}")
print(f"Sum Of Odd : {odd_sum}")
print(f"Total Sum  : {total}")

print()
print()
numb = [10, -5, 0, 20, -8, 15, 0, -3]
# Using a for loop:
# 1. Count positive numbers.
# 2. Count negative numbers.
# 3. Count zeros.
# 4. Calculate the sum of positive numbers.
# 5. Calculate the sum of negative numbers.

pos_count = 0
neg_count = 0
zero_count = 0
pos_sum = 0
neg_sum = 0

for nums in numb :
    if nums == 0 :
        zero_count += 1
    elif nums > 0 :
        pos_count += 1
        pos_sum += nums
    else :
        neg_count += 1
        neg_sum += nums       

print(f"Positive Count : {pos_count}")
print(f"Negetive Count : {neg_count}")
print(f"Positive Sum : {pos_sum}")
print(f"Negetive Sum : {neg_sum}")
print(f"Count Zero : {zero_count}")