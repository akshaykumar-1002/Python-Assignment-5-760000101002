# Write a Python program to read only the first 10 characters from a file.

filename = input("Enter file name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        print("First 10 characters:", repr(file.read(10)))
except FileNotFoundError:
    print("File not found.")
