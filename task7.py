#String operations
print("----- String Operations -----")
text = "Hi I am Satya"

print("Original:", text)
print("Upper:", text.upper())
print("Lower:", text.lower())
print("Replace:", text.replace("World", "Internnova"))
print("Find 'Python':", text.find("Python"))
print()

# List operations
print("----- List Operations -----")
fruits = ["apple", "mango", "banana"]
print("Original", fruits)

fruits.append("orange")
print("After Append:", fruits)

fruits.remove("banana")
print("After Remove:", fruits)

fruits.sort()
print("After Sort:", fruits)
print()

# Tuple
print("----- Tuple -----")
colors = ("red", "green", "blue")
print("Tuple:", colors)
print("First item:", colors[0])
print("Last item:", colors[2])
print()

# Dictionary
print("----- Dictionary -----")
student = {
    "name": "Satya Prakash Singh",
    "branch": "AIDS",
    "college": "SIRT-E",
    "marks": 80
}
print("Name:", student["name"])
print("Branch:", student["branch"])
print("College:", student["college"])
print("Marks:", student["marks"])
print()

# Sets
print("----- Set Operations -----")
numbers = {1, 2, 3}
print("Old Set:", numbers)

numbers.add(4)
print("After add:", numbers)

numbers.remove(2)
print("After remove:", numbers)