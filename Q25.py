# Write a Python program to demonstrate opening a file in write and read mode (w+).

with open("write_read.txt", "w+", encoding="utf-8") as file:
    file.write("Text written using w+ mode.")
    file.seek(0)
    print(file.read())
print("w+ allows reading and writing, but truncates an existing file when opened.")
