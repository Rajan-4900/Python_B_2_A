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