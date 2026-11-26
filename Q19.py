# Write a Python program to store the multiplication table of a given number in a text file.

n = int(input("Enter a number: "))
with open("table.txt", "w", encoding="utf-8") as file:
    for i in range(1, 11):
        file.write(f"{n} x {i} = {n*i}\\n")
print("Multiplication table saved in table.txt")
