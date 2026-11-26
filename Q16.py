# Write a Python program to demonstrate the difference between write mode and append mode.

# Write mode (w) replaces existing content; append mode (a) adds at the end.
with open("mode_demo.txt", "w", encoding="utf-8") as file:
    file.write("This is write mode.\\n")
with open("mode_demo.txt", "a", encoding="utf-8") as file:
    file.write("This line was added using append mode.\\n")
with open("mode_demo.txt", "r", encoding="utf-8") as file:
    print(file.read())
