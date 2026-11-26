# Write a Python program to create a new directory using the os module.

import os
directory = input("New directory name: ")
try:
    os.mkdir(directory)
    print("Directory created.")
except FileExistsError:
    print("Directory already exists.")
