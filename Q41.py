# Write a Python program to check whether a specified file exists using standard file-related functions.

import os
filename = input("Enter file path: ")
print("Exists:", os.path.exists(filename))
print("Is a file:", os.path.isfile(filename))
print("Is a directory:", os.path.isdir(filename))
