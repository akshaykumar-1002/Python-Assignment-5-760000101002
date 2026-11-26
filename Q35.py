# Write a Python program to search for a specific word in a file and display whether it exists.

filename = input("File name (default: sample.txt): ").strip() or "sample.txt"
word = input("Enter word to search: ").lower()
try:
    with open(filename, "r", encoding="utf-8") as file:
        exists = word in file.read().lower().split()
    print("Word exists in file." if exists else "Word does not exist in file.")
except FileNotFoundError:
    print("File not found.")
