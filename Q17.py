# Write a Python program to copy the contents of one text file into another file.

source = input("Source file (default: sample.txt): ").strip() or "sample.txt"
destination = input("Destination file (default: copied.txt): ").strip() or "copied.txt"
try:
    with open(source, "r", encoding="utf-8") as src:
        content = src.read()
    with open(destination, "w", encoding="utf-8") as dst:
        dst.write(content)
    print("File copied successfully.")
except FileNotFoundError:
    print("Source file not found.")
