# Write a Python program to read a file from a specific file pointer position.

with open("sample.txt", "r", encoding="utf-8") as file:
    position = int(input("Enter starting character position: "))
    file.seek(position)
    print("Content from that position:")
    print(file.read())
