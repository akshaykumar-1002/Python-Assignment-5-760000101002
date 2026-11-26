# Write a Python program to display the name and other available information of a file using appropriate file-related functions.

import os
filename = input("Enter file path (default: sample.txt): ").strip() or "sample.txt"
if os.path.exists(filename):
    print("Name:", os.path.basename(filename))
    print("Absolute path:", os.path.abspath(filename))
    print("Size in bytes:", os.path.getsize(filename))
    print("Is file:", os.path.isfile(filename))
    print("Is directory:", os.path.isdir(filename))
else:
    print("Path does not exist.")
