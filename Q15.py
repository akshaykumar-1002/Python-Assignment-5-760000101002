# Write a Python program to append additional text to an existing file.

text = input("Enter additional text: ")
with open("sample.txt", "a", encoding="utf-8") as file:
    file.write(text + "\\n")
print("Text appended to sample.txt")
