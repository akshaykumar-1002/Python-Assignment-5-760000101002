# Write a Python program to display only those lines of a file that contain a particular word.

filename = input("Enter file name (default: sample.txt): ").strip() or "sample.txt"
word = input("Enter word to find: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        for line_no, line in enumerate(file, 1):
            if word.lower() in line.lower():
                print(f"Line {line_no}: {line}", end="")
except FileNotFoundError:
    print("File not found.")
