# Write a Python program to count the number of uppercase and lowercase letters in a file.

filename = input("File name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()
    upper = sum(ch.isupper() for ch in text)
    lower = sum(ch.islower() for ch in text)
    print("Uppercase letters:", upper)
    print("Lowercase letters:", lower)
except FileNotFoundError:
    print("File not found.")
