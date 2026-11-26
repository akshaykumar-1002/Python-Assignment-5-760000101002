# Write a Python program to rename a text file and then display its contents.

import os
old_name = input("Current filename (default: sample.txt): ").strip() or "sample.txt"
new_name = input("New filename (example: renamed.txt): ")
try:
    if os.path.isfile(old_name) and not os.path.exists(new_name):
        os.rename(old_name, new_name)
        with open(new_name, "r", encoding="utf-8") as file:
            print(file.read())
    else:
        print("Source file missing or destination already exists.")
except OSError as error:
    print("Rename failed:", error)
