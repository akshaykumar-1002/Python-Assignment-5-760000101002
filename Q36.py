# Write a Python program to find the longest word in a text file.

filename = input("File name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        words = file.read().split()
    if words:
        longest = max(words, key=len)
        print("Longest word:", longest)
        print("Length:", len(longest))
    else:
        print("File is empty.")
except FileNotFoundError:
    print("File not found.")
