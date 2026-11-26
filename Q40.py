# Write a Python program to merge the contents of two text files into a third file.

file1 = input("First file (default: sample.txt): ").strip() or "sample.txt"
file2 = input("Second file: ").strip()
try:
    with open(file1, "r", encoding="utf-8") as f:
        first = f.read()
    with open(file2, "r", encoding="utf-8") as f:
        second = f.read()
    with open("merged.txt", "w", encoding="utf-8") as f:
        f.write(first + "\\n" + second)
    print("Merged content saved in merged.txt")
except (FileNotFoundError, OSError) as error:
    print("Could not merge files:", error)
