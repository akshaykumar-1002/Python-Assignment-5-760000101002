# Write a Python program to demonstrate opening a file in read mode (r).

with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.read())
