# Write a Python program to read a text file and convert all lowercase letters into uppercase letters in another file.

source = input("Source file (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(source, "r", encoding="utf-8") as file:
        content = file.read()
    with open("uppercase.txt", "w", encoding="utf-8") as file:
        file.write(content.upper())
    print("Uppercase content saved in uppercase.txt")
except FileNotFoundError:
    print("Source file not found.")
