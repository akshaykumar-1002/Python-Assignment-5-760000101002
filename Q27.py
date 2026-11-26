# Write a Python program to display the current file pointer position using tell().

with open("sample.txt", "r", encoding="utf-8") as file:
    print("Initial position:", file.tell())
    file.read(5)
    print("Position after reading 5 characters:", file.tell())
