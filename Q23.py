# Write a Python program to demonstrate opening a file in append mode (a).

with open("append_mode.txt", "a", encoding="utf-8") as file:
    file.write("This line is added in append mode (a).\\n")
print("Data appended to append_mode.txt")
