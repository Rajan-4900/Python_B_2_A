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