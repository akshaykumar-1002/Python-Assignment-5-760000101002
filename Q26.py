# Write a Python program to demonstrate opening a file in append and read mode (a+).

with open("append_read.txt", "a+", encoding="utf-8") as file:
    file.write("New appended line.\\n")
    file.seek(0)
    print(file.read())
print("a+ allows reading and appending; writing is always at the end.")
