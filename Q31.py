# Write a Python program to count the number of vowels in a text file.

filename = input("File name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read().lower()
    print("Vowel count:", sum(ch in "aeiou" for ch in text))
except FileNotFoundError:
    print("File not found.")
