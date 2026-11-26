# Write a Python program to count the number of digits and special characters in a text file.

filename = input("File name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()
    digits = sum(ch.isdigit() for ch in text)
    special = sum(not ch.isalnum() and not ch.isspace() for ch in text)
    print("Digits:", digits)
    print("Special characters:", special)
except FileNotFoundError:
    print("File not found.")
