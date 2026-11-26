# Write a Python program to change the file pointer position using seek().

with open("sample.txt", "r", encoding="utf-8") as file:
    file.seek(5)
    print("Position after seek(5):", file.tell())
    print("Remaining content:", file.read())
