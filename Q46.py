# Write a Python program to display all filenames present in a specified directory.

import os
directory = input("Directory path (default: current directory): ").strip() or "."
if os.path.isdir(directory):
    for name in os.listdir(directory):
        print(name)
else:
    print("Directory does not exist.")
