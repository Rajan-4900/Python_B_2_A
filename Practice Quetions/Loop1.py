# Write a Python program using a for loop.

# You are given the following list of marks:
marks = [45, 78, 32, 90, 65, 28, 85, 50]

# Your program should:
# 1. Print each student's marks one by one.
# 2. Count how many students passed (passing marks = 35).
# 3. Count how many students failed (below 35).
# 4. Calculate the total marks.
# 5. Calculate the average marks.

passed = 0
failed = 0
total = 0
for mark in marks :
    print(f"Marks : {mark}")
    total += mark

    if mark >= 35:
        passed += 1
    else :
        failed += 1
avg = total/ len(marks)

print()
print(f"Passed Student: {passed}")
print(f"Failed Student: {failed}")
print(f"Total Marks: {total}")
print(f"Average Marks: {avg}")