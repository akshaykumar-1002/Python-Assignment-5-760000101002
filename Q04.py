# Write a Python program to read a file line by line using the readline() function.

filename = input("Enter file name (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(filename, "r", encoding="utf-8") as file:
        line_number = 1
        while True:
            line = file.readline()
            if not line:
                break
            print(f"{line_number}: {line}", end="")
            line_number += 1
except FileNotFoundError:
    print("File not found.")
