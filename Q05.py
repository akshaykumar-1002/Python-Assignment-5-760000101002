# Write a Python program to read all lines of a file using the readlines() function.

filename = input("Enter file name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    for line in lines:
        print(line, end="")
except FileNotFoundError:
    print("File not found.")
