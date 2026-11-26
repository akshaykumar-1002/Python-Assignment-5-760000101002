# Write a Python program to rename an existing file using the os module.

import os
old_name = input("Current filename: ")
new_name = input("New filename: ")
if os.path.isfile(old_name) and not os.path.exists(new_name):
    os.rename(old_name, new_name)
    print("File renamed successfully.")
else:
    print("Source file missing or destination already exists.")
