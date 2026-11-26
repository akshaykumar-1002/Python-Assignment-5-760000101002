# Write a Python program to check whether a specified path represents a file or directory.

import os
path = input("Enter path: ")
print("Is file:", os.path.isfile(path))
print("Is directory:", os.path.isdir(path))
