# Loop through a Dictionary
# We can use a for loop to access dictionary keys.
student = {
    "name" : "Python",
    "version" : "3.3v",
    "types" : "Language"
}
for i in student :
    print(i)

print()
for key, value in student.items():
    print(key, value)

print()
for key in student:
    print(student[key])

print()
students = {
    "Name" : "Rajan",
    "Age" : 21,
    "Place" : "Bangalore"
}

for key_std, value_std in students.items():
    print(key_std, value_std)

# Remember:
# - print(key) → name, age, course
# - print(student[key]) → Rajan, 24, CSE

print()
# Calculate total marks using a Dictionary
# Imagine we have a student's marks in three subjects.
marks = {
    "Python" : 85,
    "Java" : 75,
    "SQL" : 90
}

total = 0
for subject, marks in marks.items():
    total += marks

print("Total Marks = ", total)      # output/ 250

print()
mark = {
    "Maths" : 80,
    "Science" : 70,
    "English" : 90 
}
total1 = 0
for sub, mark in mark.items():
    total1 += mark
print("Total Marks Is = ", total1)

print()
marksSub = {
    "Maths" : 60,
    "Science" : 80,
    "English" : 100
}
sum = 0
for subj in marksSub.values():
    sum += subj
average = sum / len(marksSub)
print(average)