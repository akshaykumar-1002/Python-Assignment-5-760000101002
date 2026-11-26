# Write a Python program to display the contents of a file in reverse order of lines.

filename = input("Enter file name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    for line in reversed(lines):
        print(line, end="")
except FileNotFoundError:
    print("File not found.")
