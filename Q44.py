# Write a Python program to delete an existing file using the os module.

import os
filename = input("Enter file to delete: ")
if os.path.isfile(filename):
    os.remove(filename)
    print("File deleted.")
else:
    print("File does not exist.")
