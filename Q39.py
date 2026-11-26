# Write a Python program to read a file and write its contents into another file in reverse character order.

source = input("Source file (default: sample.txt): ").strip() or "sample.txt"
try:
    with open(source, "r", encoding="utf-8") as file:
        content = file.read()
    with open("reversed.txt", "w", encoding="utf-8") as file:
        file.write(content[::-1])
    print("Reversed character content saved in reversed.txt")
except FileNotFoundError:
    print("Source file not found.")
