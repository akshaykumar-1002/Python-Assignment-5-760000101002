# Write a Python program to count the occurrences of a particular word in a text file.

filename = input("File name (default: sample.txt): ").strip() or "sample.txt"
word = input("Enter word: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        words = file.read().lower().split()
    print("Occurrences:", words.count(word.lower()))
except FileNotFoundError:
    print("File not found.")
