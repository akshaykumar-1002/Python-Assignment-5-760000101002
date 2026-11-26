# Write a Python program to read the entire contents of a file using the read() function.

filename = input("Enter file name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    print("File contents:")
    print(content)
except FileNotFoundError:
    print("File not found.")
