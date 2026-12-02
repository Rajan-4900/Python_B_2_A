# 1. What is a Dictionary?
# A dictionary stores data in key-value pairs.

# Think of it like a student's details:
# - Name → Rajan
# - Age → 21
# - Course → CSE

student = {
    "Name" : "Rajan",
    "Age": 21,
    "Course" : "CSE"
}
print(student)
print(student["Name"])

print()
# Adding and updating dictionary values
# In a dictionary, we can add a new key-value pair or update an existing value using the key.

# A. Adding a new item
student["College"] = "City"
print(student)
print(student["College"])

# B. Updating an existing item "College" --> "City"
student["Course"] = "Computer Science Engineering"
print(student)

# C. Updating Key in diction by removing exisitng Key
student["City"] = student.pop("College")            # it will upate the key College --> City the value will remain same
print(student)
print(student["City"])
print()
student["City"] = "Bangalore"                       # Value is updated for the City
print(student)
print(student["City"])

print()
# len() — Count items
# len() counts how many key-value pairs are present in a dictionary.
print(len(student))

print()
# keys() — Get all keys
# keys() returns all the keys present in the dictionary.
print(student.keys())

print()
# values() — Get all values
# The values() method returns all the values from a dictionary.
print(student.values())

print()
# items() — Get keys and values together
# The items() method returns every key-value pair as a tuple.
print(student.items())

print()
# get() — Access a value safely
# We normally access a value using its key:
print(student["Name"])      # this will gives the output becaus this key is there in the dict
# print(student["Class"])     # this gives error because this key is not there in dict
# for this above error to avoice this we use get()
print(student.get("Name"))
print(student.get("Class"))     # this will not give error but in the output it will give "None"
print(student.get("Class", "Key Not Created"))      # this is the default value given instead of error or None

print()
# update() — Add or update multiple items
# The update() method can add new key-value pairs and update existing ones.
student.update({"Course": "CSE"})           # update() can add new keys and update existing keys in one operation.
print(student)
print(student["Course"])

print()
# pop() — Remove an item using its key
# pop() removes the specified key and returns its value.
print(f"before poping the key : {student}")
student.pop("Course")
print(f"After Poping the key : {student}")

# remove = student.pop("Course")
# print(remove)

print()
# popitem() — Remove the last inserted item
# In modern Python, popitem() removes the last inserted key-value pair.
print(student.popitem())        # it will removes the recently added key value pair
print(student)

print()
# setdefault() — Get a value or add a default
# setdefault() works like this:
# - If the key exists → returns its current value.
# - If the key doesn't exist → adds the key with the given default value and returns it.
student.setdefault("Age", 25)       # the vaues is not changed because this key exists in the dict 
# and it will returns the same value (Even though we gave 25, the existing value 21 is not changed.)
print(student)

student.setdefault("teacher" , "maths")         # Here, "teacher" was missing, so Python added it.
print(student)

print()
# copy() — Copy a dictionary
# copy() creates a separate, shallow copy of the dictionary.
student1 = student.copy()
print(student1)
print(student)

print()
# updating the shallow copy dictionary student1
student1["Age"] = 25
print(student1)
print(student)

print()
# clear() — Remove all items
# clear() removes every item from the dictionary.
student1.clear()
print(student1)
print(student)