# Write a Python program to write five student names into a text file.

names = []
for i in range(5):
    names.append(input(f"Enter student name {i+1}: "))
with open("students.txt", "w", encoding="utf-8") as file:
    for name in names:
        file.write(name + "\\n")
print("Five names saved in students.txt")
