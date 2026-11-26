# Write a Python program to demonstrate the use of os.path.exists() and os.path.getsize().

import os
path = input("Enter path (default: sample.txt): ").strip() or "sample.txt"
print("Path exists:", os.path.exists(path))
if os.path.exists(path) and os.path.isfile(path):
    print("File size:", os.path.getsize(path), "bytes")
else:
    print("Path is missing or is not a file.")
