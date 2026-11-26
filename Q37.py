# Write a Python program to read a file and display only those lines that start with a particular character.

filename = input("File name (default: sample.txt): ").strip() or "sample.txt"
character = input("Enter starting character: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if line.startswith(character):
                print(line, end="")
except FileNotFoundError:
    print("File not found.")
