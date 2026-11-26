# Write a Python program to demonstrate opening a file in write mode (w).

with open("write_mode.txt", "w", encoding="utf-8") as file:
    file.write("This file is opened in write mode (w).\\n")
print("Data written to write_mode.txt")
