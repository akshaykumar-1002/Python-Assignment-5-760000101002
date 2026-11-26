# Write a Python program to count the total number of words in a text file.

filename = input("Enter file name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        print("Total words:", len(file.read().split()))
except FileNotFoundError:
    print("File not found.")
