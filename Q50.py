# Write a Python program to create a text file, write data into it, read its contents, close it and finally delete it.

import os
filename = "temporary_assignment5.txt"
file = open(filename, "w", encoding="utf-8")
file.write("This is Assignment 5 file handling.\\n")
file.close()
print("File written and closed.")
file = open(filename, "r", encoding="utf-8")
print("File contents:")
print(file.read())
file.close()
print("File closed:", file.closed)
os.remove(filename)
print("File deleted.")
