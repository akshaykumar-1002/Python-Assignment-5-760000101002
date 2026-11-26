# Write a Python program to demonstrate opening a file in read and write mode (r+).

with open("read_write.txt", "w", encoding="utf-8") as file:
    file.write("Original text.")
with open("read_write.txt", "r+", encoding="utf-8") as file:
    print("Read:", file.read())
    file.seek(0)
    file.write("Updated")
print("r+ allows both reading and writing without truncating the file.")
