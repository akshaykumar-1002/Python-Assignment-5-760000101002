# Write a Python program to write multiple lines into a file using the writelines() function.

lines = ["Python\\n", "File Handling\\n", "Using writelines()\\n"]
with open("lines.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
print("Multiple lines written to lines.txt")
