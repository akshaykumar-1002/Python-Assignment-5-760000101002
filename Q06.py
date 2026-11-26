# Write a Python program to count the total number of characters in a text file.

filename = input("Enter file name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        print("Total characters:", len(file.read()))
except FileNotFoundError:
    print("File not found.")
