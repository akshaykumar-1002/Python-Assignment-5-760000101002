# Write a Python program to open an existing text file in read mode and display its contents.

filename = input("Enter file name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found. Create the file first.")
