# Write a Python program to demonstrate the use of close() and check whether a file is closed.

file = open("sample.txt", "r", encoding="utf-8")
print(file.read(20))
file.close()
print("Is file closed?", file.closed)
